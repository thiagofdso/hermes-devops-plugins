"""Hermes plugin: Linux uinput clicks and Shop scroll drags.

Registers a `left_click` tool that clicks at absolute screen coordinates without
pyautogui/xdotool, plus Shop-specific drag tools anchored on the Normal Pack
button area. It avoids a runtime evdev dependency by talking to /dev/uinput with
the stdlib.
"""

from __future__ import annotations

import json
import os
import platform
import struct
import time
from dataclasses import dataclass
from fcntl import ioctl
from typing import Any


# Linux input-event constants.
EV_SYN = 0x00
EV_KEY = 0x01
EV_ABS = 0x03
SYN_REPORT = 0
BTN_LEFT = 0x110
BTN_RIGHT = 0x111
BTN_TOUCH = 0x14A
ABS_X = 0x00
ABS_Y = 0x01
BUS_USB = 0x03
INPUT_PROP_DIRECT = 0x01

# uinput ioctls. Generated from asm-generic/ioctl.h for _IO/_IOW('U', ...).
UI_DEV_CREATE = 0x5501
UI_DEV_DESTROY = 0x5502
UI_DEV_SETUP = 0x405C5503
UI_ABS_SETUP = 0x401C5504
UI_SET_EVBIT = 0x40045564
UI_SET_KEYBIT = 0x40045565
UI_SET_ABSBIT = 0x40045567
UI_SET_PROPBIT = 0x4004556E


LEFT_CLICK_SCHEMA = {
    "name": "left_click",
    "description": (
        "Click the local Linux desktop at absolute screen coordinates using "
        "/dev/uinput. Coordinates are in screen pixels; by default the input "
        "device is calibrated for 1920x1080."
    ),
    "parameters": {
        "type": "object",
        "properties": {
            "x": {"type": "integer", "description": "Absolute X coordinate in screen pixels.", "minimum": 0},
            "y": {"type": "integer", "description": "Absolute Y coordinate in screen pixels.", "minimum": 0},
            "screen_width": {"type": "integer", "description": "Screen width used to calibrate the absolute pointer range.", "default": 1920, "minimum": 1},
            "screen_height": {"type": "integer", "description": "Screen height used to calibrate the absolute pointer range.", "default": 1080, "minimum": 1},
            "press_seconds": {"type": "number", "description": "How long to hold the click/touch down before releasing.", "default": 0.1, "minimum": 0.01, "maximum": 1.0},
            "mode": {
                "type": "string",
                "description": (
                    "Input device style. direct_touch sends BTN_TOUCH + BTN_LEFT "
                    "from an INPUT_PROP_DIRECT absolute device, which works better "
                    "for some Wayland/game canvases. mouse keeps the previous "
                    "absolute mouse behavior."
                ),
                "enum": ["direct_touch", "mouse"],
                "default": "direct_touch",
            },
        },
        "required": ["x", "y"],
        "additionalProperties": False,
    },
}


SHOP_SCROLL_UP_SCHEMA = {
    "name": "shop_scroll_up",
    "description": (
        "Swipe/drag upward on the hidden Shop list scrollbar using the Normal Pack "
        "button area as the base coordinate. Use this to reveal buttons/items below."
    ),
    "parameters": {
        "type": "object",
        "properties": {
            "x": {"type": "integer", "description": "Drag X coordinate; defaults to Normal Pack center.", "default": 165, "minimum": 0},
            "start_y": {"type": "integer", "description": "Drag start Y; defaults to Normal Pack center.", "default": 436, "minimum": 0},
            "end_y": {"type": "integer", "description": "Drag end Y for upward swipe.", "default": 260, "minimum": 0},
            "screen_width": {"type": "integer", "description": "Screen width used to calibrate the absolute pointer range.", "default": 1920, "minimum": 1},
            "screen_height": {"type": "integer", "description": "Screen height used to calibrate the absolute pointer range.", "default": 1080, "minimum": 1},
            "duration_seconds": {"type": "number", "description": "How long the drag movement takes.", "default": 0.35, "minimum": 0.05, "maximum": 2.0},
            "steps": {"type": "integer", "description": "Number of intermediate pointer moves.", "default": 16, "minimum": 2, "maximum": 100},
        },
        "additionalProperties": False,
    },
}


SHOP_SCROLL_DOWN_SCHEMA = {
    "name": "shop_scroll_down",
    "description": (
        "Swipe/drag downward on the hidden Shop list scrollbar using the Normal Pack "
        "button area as the base coordinate. Use this to return to buttons/items above."
    ),
    "parameters": {
        "type": "object",
        "properties": {
            "x": {"type": "integer", "description": "Drag X coordinate; defaults to Normal Pack center.", "default": 165, "minimum": 0},
            "start_y": {"type": "integer", "description": "Drag start Y; defaults to Normal Pack center.", "default": 436, "minimum": 0},
            "end_y": {"type": "integer", "description": "Drag end Y for downward swipe.", "default": 610, "minimum": 0},
            "screen_width": {"type": "integer", "description": "Screen width used to calibrate the absolute pointer range.", "default": 1920, "minimum": 1},
            "screen_height": {"type": "integer", "description": "Screen height used to calibrate the absolute pointer range.", "default": 1080, "minimum": 1},
            "duration_seconds": {"type": "number", "description": "How long the drag movement takes.", "default": 0.35, "minimum": 0.05, "maximum": 2.0},
            "steps": {"type": "integer", "description": "Number of intermediate pointer moves.", "default": 16, "minimum": 2, "maximum": 100},
        },
        "additionalProperties": False,
    },
}


@dataclass(frozen=True)
class ClickRequest:
    x: int
    y: int
    screen_width: int = 1920
    screen_height: int = 1080
    press_seconds: float = 0.1
    mode: str = "direct_touch"


@dataclass(frozen=True)
class DragRequest:
    x: int = 165
    start_y: int = 436
    end_y: int = 260
    screen_width: int = 1920
    screen_height: int = 1080
    duration_seconds: float = 0.35
    steps: int = 16


def _check_requirements() -> bool:
    return platform.system().lower() == "linux" and os.access("/dev/uinput", os.W_OK)


def _ioctl(fd: int, request: int, value: int) -> None:
    # The uinput UI_SET_*BIT ioctls expect the bit number as the ioctl arg.
    # Passing packed bytes makes fcntl.ioctl treat the request as pointer-style
    # mutable data and the kernel rejects it with EINVAL on this host.
    ioctl(fd, request, int(value))


def _emit(fd: int, ev_type: int, code: int, value: int) -> None:
    now = time.time()
    sec = int(now)
    usec = int((now - sec) * 1_000_000)
    os.write(fd, struct.pack("llHHi", sec, usec, ev_type, code, int(value)))


def _sync(fd: int) -> None:
    _emit(fd, EV_SYN, SYN_REPORT, 0)


def _setup_abs_axis(fd: int, code: int, minimum: int, maximum: int) -> None:
    # struct uinput_abs_setup { __u16 code; padding; struct input_absinfo; }
    # input_absinfo fields: value, minimum, maximum, fuzz, flat, resolution.
    ioctl(fd, UI_ABS_SETUP, struct.pack("Hxxiiiiii", code, 0, minimum, maximum, 0, 0, 0))


def _setup_device(fd: int, name: bytes) -> None:
    # struct uinput_setup { struct input_id id; char name[80]; __u32 ff_effects_max; }
    ioctl(fd, UI_DEV_SETUP, struct.pack("HHHH80sI", BUS_USB, 0x0001, 0x0001, 0x0001, name, 0))


def _legacy_write_user_dev(fd: int, name: bytes, screen_width: int, screen_height: int) -> None:
    absmax = [0] * 64
    absmin = [0] * 64
    absfuzz = [0] * 64
    absflat = [0] * 64
    absmax[ABS_X] = int(screen_width)
    absmax[ABS_Y] = int(screen_height)
    user_dev = struct.pack(
        "80sHHHHI" + "64i" * 4,
        name,
        BUS_USB,
        0x0001,
        0x0001,
        0x0001,
        0,
        *absmax,
        *absmin,
        *absfuzz,
        *absflat,
    )
    os.write(fd, user_dev)


def _create_uinput_device(fd: int, screen_width: int, screen_height: int, mode: str) -> None:
    _ioctl(fd, UI_SET_EVBIT, EV_KEY)
    _ioctl(fd, UI_SET_KEYBIT, BTN_LEFT)
    _ioctl(fd, UI_SET_KEYBIT, BTN_RIGHT)
    if mode == "direct_touch":
        _ioctl(fd, UI_SET_KEYBIT, BTN_TOUCH)
    _ioctl(fd, UI_SET_EVBIT, EV_ABS)
    _ioctl(fd, UI_SET_ABSBIT, ABS_X)
    _ioctl(fd, UI_SET_ABSBIT, ABS_Y)
    if mode == "direct_touch":
        _ioctl(fd, UI_SET_PROPBIT, INPUT_PROP_DIRECT)

    name = (b"Hermes Direct Touch" if mode == "direct_touch" else b"Virtual Mouse ABS")[:79]

    try:
        # Match evdev.UInput on current kernels: set ABS metadata via UI_ABS_SETUP
        # and device metadata via UI_DEV_SETUP, then create the device.
        _setup_abs_axis(fd, ABS_X, 0, int(screen_width) - 1)
        _setup_abs_axis(fd, ABS_Y, 0, int(screen_height) - 1)
        _setup_device(fd, name)
    except OSError:
        # Fallback for old kernels, equivalent to the legacy evdev path.
        _legacy_write_user_dev(fd, name, screen_width, screen_height)

    ioctl(fd, UI_DEV_CREATE)
    time.sleep(0.5)


def _perform_left_click(req: ClickRequest) -> dict[str, Any]:
    x = max(0, min(int(req.x), int(req.screen_width) - 1))
    y = max(0, min(int(req.y), int(req.screen_height) - 1))

    fd = os.open("/dev/uinput", os.O_WRONLY | os.O_NONBLOCK)
    created = False
    try:
        _create_uinput_device(fd, req.screen_width, req.screen_height, req.mode)
        created = True
        _emit(fd, EV_ABS, ABS_X, x)
        _emit(fd, EV_ABS, ABS_Y, y)
        _sync(fd)
        time.sleep(0.05)
        if req.mode == "direct_touch":
            _emit(fd, EV_KEY, BTN_TOUCH, 1)
        _emit(fd, EV_KEY, BTN_LEFT, 1)
        _sync(fd)
        time.sleep(float(req.press_seconds))
        _emit(fd, EV_KEY, BTN_LEFT, 0)
        if req.mode == "direct_touch":
            _emit(fd, EV_KEY, BTN_TOUCH, 0)
        _sync(fd)
        return {
            "success": True,
            "clicked": {"x": x, "y": y},
            "screen": {"width": req.screen_width, "height": req.screen_height},
            "method": (
                "linux-uinput-direct-touch" if req.mode == "direct_touch" else "linux-uinput-absolute-mouse"
            ),
        }
    finally:
        if created:
            try:
                ioctl(fd, UI_DEV_DESTROY)
            except OSError:
                pass
        os.close(fd)


def _perform_direct_drag(req: DragRequest, direction: str) -> dict[str, Any]:
    x = max(0, min(int(req.x), int(req.screen_width) - 1))
    start_y = max(0, min(int(req.start_y), int(req.screen_height) - 1))
    end_y = max(0, min(int(req.end_y), int(req.screen_height) - 1))
    steps = max(2, min(int(req.steps), 100))
    duration = max(0.05, min(float(req.duration_seconds), 2.0))

    fd = os.open("/dev/uinput", os.O_WRONLY | os.O_NONBLOCK)
    created = False
    try:
        _create_uinput_device(fd, req.screen_width, req.screen_height, "direct_touch")
        created = True
        _emit(fd, EV_ABS, ABS_X, x)
        _emit(fd, EV_ABS, ABS_Y, start_y)
        _sync(fd)
        time.sleep(0.05)
        _emit(fd, EV_KEY, BTN_TOUCH, 1)
        _emit(fd, EV_KEY, BTN_LEFT, 1)
        _sync(fd)
        time.sleep(0.05)
        for idx in range(1, steps + 1):
            y = round(start_y + ((end_y - start_y) * idx / steps))
            _emit(fd, EV_ABS, ABS_X, x)
            _emit(fd, EV_ABS, ABS_Y, y)
            _sync(fd)
            time.sleep(duration / steps)
        _emit(fd, EV_KEY, BTN_LEFT, 0)
        _emit(fd, EV_KEY, BTN_TOUCH, 0)
        _sync(fd)
        return {
            "success": True,
            "dragged": {"x": x, "start_y": start_y, "end_y": end_y},
            "screen": {"width": req.screen_width, "height": req.screen_height},
            "direction": direction,
            "method": "linux-uinput-direct-touch-drag",
        }
    finally:
        if created:
            try:
                ioctl(fd, UI_DEV_DESTROY)
            except OSError:
                pass
        os.close(fd)


def handle_left_click(params: dict[str, Any], **kwargs: Any) -> str:
    del kwargs
    try:
        req = ClickRequest(
            x=int(params["x"]),
            y=int(params["y"]),
            screen_width=int(params.get("screen_width", 1920)),
            screen_height=int(params.get("screen_height", 1080)),
            press_seconds=float(params.get("press_seconds", 0.1)),
            mode=str(params.get("mode", "direct_touch")),
        )
        if req.screen_width <= 0 or req.screen_height <= 0:
            raise ValueError("screen_width and screen_height must be positive")
        if req.mode not in {"direct_touch", "mouse"}:
            raise ValueError("mode must be 'direct_touch' or 'mouse'")
        if not os.path.exists("/dev/uinput"):
            raise RuntimeError("/dev/uinput does not exist")
        if not os.access("/dev/uinput", os.W_OK):
            raise PermissionError("No write permission for /dev/uinput")
        return json.dumps(_perform_left_click(req), ensure_ascii=False)
    except Exception as exc:
        return json.dumps({"success": False, "error": str(exc), "type": type(exc).__name__}, ensure_ascii=False)


def _handle_shop_scroll(params: dict[str, Any], direction: str, default_end_y: int) -> str:
    try:
        req = DragRequest(
            x=int(params.get("x", 165)),
            start_y=int(params.get("start_y", 436)),
            end_y=int(params.get("end_y", default_end_y)),
            screen_width=int(params.get("screen_width", 1920)),
            screen_height=int(params.get("screen_height", 1080)),
            duration_seconds=float(params.get("duration_seconds", 0.35)),
            steps=int(params.get("steps", 16)),
        )
        if req.screen_width <= 0 or req.screen_height <= 0:
            raise ValueError("screen_width and screen_height must be positive")
        if not os.path.exists("/dev/uinput"):
            raise RuntimeError("/dev/uinput does not exist")
        if not os.access("/dev/uinput", os.W_OK):
            raise PermissionError("No write permission for /dev/uinput")
        return json.dumps(_perform_direct_drag(req, direction), ensure_ascii=False)
    except Exception as exc:
        return json.dumps({"success": False, "error": str(exc), "type": type(exc).__name__}, ensure_ascii=False)


def handle_shop_scroll_up(params: dict[str, Any], **kwargs: Any) -> str:
    del kwargs
    return _handle_shop_scroll(params, "up", 260)


def handle_shop_scroll_down(params: dict[str, Any], **kwargs: Any) -> str:
    del kwargs
    return _handle_shop_scroll(params, "down", 610)


def register(ctx) -> None:
    if platform.system().lower() != "linux":
        return
    ctx.register_tool(
        name="left_click",
        toolset="left_click",
        schema=LEFT_CLICK_SCHEMA,
        handler=handle_left_click,
        check_fn=_check_requirements,
        emoji="🖱️",
    )
    ctx.register_tool(
        name="shop_scroll_up",
        toolset="left_click",
        schema=SHOP_SCROLL_UP_SCHEMA,
        handler=handle_shop_scroll_up,
        check_fn=_check_requirements,
        emoji="⬆️",
    )
    ctx.register_tool(
        name="shop_scroll_down",
        toolset="left_click",
        schema=SHOP_SCROLL_DOWN_SCHEMA,
        handler=handle_shop_scroll_down,
        check_fn=_check_requirements,
        emoji="⬇️",
    )
