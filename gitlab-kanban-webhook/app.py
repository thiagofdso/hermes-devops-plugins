from __future__ import annotations

import json
import os
import shlex
import subprocess
from typing import Any, Optional

from fastapi import FastAPI, Header, HTTPException, Request
from pydantic import BaseModel


app = FastAPI(title="GitLab MR -> Hermes Kanban Webhook")


def env(name: str, default: Optional[str] = None) -> Optional[str]:
    value = os.getenv(name)
    if value is None or value == "":
        return default
    return value


def env_str(name: str, default: str) -> str:
    value = env(name, default)
    return default if value is None else value


GITLAB_SECRET_TOKEN = env("GITLAB_SECRET_TOKEN")
HERMES_BIN = env_str("HERMES_BIN", "hermes")
KANBAN_BOARD = env_str("KANBAN_BOARD", "default")
KANBAN_ASSIGNEE = env_str("KANBAN_ASSIGNEE", "devops")
KANBAN_TENANT = env("KANBAN_TENANT")
KANBAN_WORKSPACE = env_str("KANBAN_WORKSPACE", "scratch")
KANBAN_PRIORITY = env_str("KANBAN_PRIORITY", "0")
KANBAN_MAX_RUNTIME = env_str("KANBAN_MAX_RUNTIME", "45m")
KANBAN_CREATED_BY = env_str("KANBAN_CREATED_BY", "gitlab-webhook")
KANBAN_SKILLS = [s.strip() for s in env_str("KANBAN_SKILLS", "requesting-code-review").split(",") if s.strip()]
GITLAB_API_BASE_URL = env_str("GITLAB_API_BASE_URL", "https://gitlab.com/api/v4")
ALLOWED_ACTIONS = {a.strip() for a in env_str("GITLAB_MR_ACTIONS", "open,update,reopen").split(",") if a.strip()}
# delivery: one task per GitLab delivery/event, using X-Gitlab-Event-UUID when present.
# mr: one task per MR while non-archived, useful to avoid repeated review tasks on updates.
IDEMPOTENCY_MODE = env_str("IDEMPOTENCY_MODE", "delivery")


class WebhookResult(BaseModel):
    status: str
    reason: Optional[str] = None
    task_id: Optional[str] = None
    assignee: Optional[str] = None
    board: Optional[str] = None
    command: Optional[list[str]] = None
    kanban_output: Optional[Any] = None


def pick(d: dict[str, Any], *keys: str, default: Any = None) -> Any:
    cur: Any = d
    for key in keys:
        if not isinstance(cur, dict) or key not in cur:
            return default
        cur = cur[key]
    return cur


def require_secret(x_gitlab_token: Optional[str]) -> None:
    if not GITLAB_SECRET_TOKEN:
        raise HTTPException(status_code=500, detail="GITLAB_SECRET_TOKEN não configurado no servidor")
    if not x_gitlab_token or x_gitlab_token != GITLAB_SECRET_TOKEN:
        raise HTTPException(status_code=401, detail="Token inválido")


def build_body(payload: dict[str, Any]) -> str:
    user_name = pick(payload, "user", "name", default="")
    username = pick(payload, "user", "username", default="")
    project_name = pick(payload, "project", "name", default="")
    project_url = pick(payload, "project", "web_url", default="")
    project_id = pick(payload, "project", "id", default="")
    attrs = payload.get("object_attributes") or {}
    mr_iid = attrs.get("iid") or attrs.get("id") or ""

    lines = [
        "Analise este Merge Request do GitLab como agente DevOps/revisor técnico.",
        "",
        "Objetivo:",
        "- avaliar riscos de infraestrutura, CI/CD, segurança, observabilidade, deploy e impacto operacional;",
        "- verificar compatibilidade com a branch alvo;",
        "- apontar problemas objetivos e recomendações práticas;",
        "- consultar o MR/diff usando a URL abaixo quando o ambiente permitir;",
        "- OBRIGATÓRIO: ao final, publicar um comentário no próprio Merge Request com o resultado da análise;",
        "- OBRIGATÓRIO: depois de comentar no GitLab, concluir esta tarefa Kanban com um resumo e informar a URL/identificador do comentário, se disponível.",
        "",
        "Formato mínimo do comentário no MR:",
        "```markdown",
        "## Análise DevOps automatizada",
        "",
        "**Veredito:** Aprovado | Aprovado com ressalvas | Requer alterações",
        "",
        "### Principais achados",
        "- ...",
        "",
        "### Riscos DevOps/operacionais",
        "- ...",
        "",
        "### Recomendações",
        "- ...",
        "```",
        "",
        "Como comentar no GitLab:",
        "- Preferir a API de Notes do GitLab: POST /projects/:project_id/merge_requests/:mr_iid/notes.",
        "- Usar token do ambiente, se disponível, como GITLAB_API_TOKEN ou PRIVATE-TOKEN equivalente.",
        "- Não exponha tokens, credenciais ou detalhes sensíveis no comentário, logs ou resumo.",
        "- Use as credenciais e o procedimento GitLab já configurados no perfil/agente responsável.",
        "",
        "Dados do evento:",
        f"- Ação: {attrs.get('action', '')}",
        f"- Projeto: {project_name}",
        f"- Project ID: {project_id}",
        f"- URL do projeto: {project_url}",
        f"- MR: !{mr_iid}",
        f"- URL do MR: {attrs.get('url', '')}",
        f"- Título: {attrs.get('title', '')}",
        f"- Autor: {user_name} (@{username})" if username else f"- Autor: {user_name}",
        f"- Branch origem: {attrs.get('source_branch', '')}",
        f"- Branch destino: {attrs.get('target_branch', '')}",
        "",
        "Descrição do MR:",
        attrs.get("description") or "(sem descrição)",
        "",
        "Payload bruto do webhook:",
        json.dumps(payload, ensure_ascii=False, indent=2, sort_keys=True),
    ]
    return "\n".join(lines)


def build_idempotency_key(payload: dict[str, Any], event_uuid: Optional[str]) -> str:
    project_id = pick(payload, "project", "id") or pick(payload, "project", "web_url", default="unknown-project")
    attrs = payload.get("object_attributes") or {}
    mr_iid = attrs.get("iid") or attrs.get("id") or "unknown-mr"
    action = attrs.get("action") or "unknown-action"

    if IDEMPOTENCY_MODE == "mr":
        return f"gitlab-mr-review:{project_id}:{mr_iid}"

    delivery_id = event_uuid or attrs.get("last_commit", {}).get("id") or attrs.get("updated_at") or action
    return f"gitlab-mr-review:{project_id}:{mr_iid}:{action}:{delivery_id}"


def create_kanban_task(payload: dict[str, Any], event_uuid: Optional[str]) -> tuple[Optional[str], list[str], Any]:
    attrs = payload.get("object_attributes") or {}
    project_name = pick(payload, "project", "name", default="Projeto")
    mr_iid = attrs.get("iid") or attrs.get("id") or "?"
    title = attrs.get("title") or "Merge Request sem título"

    task_title = f"[GitLab MR] {project_name} !{mr_iid}: {title}"
    body = build_body(payload)
    idempotency_key = build_idempotency_key(payload, event_uuid)

    cmd = [
        HERMES_BIN,
        "kanban",
        "--board",
        KANBAN_BOARD,
        "create",
        task_title,
        "--body",
        body,
        "--assignee",
        KANBAN_ASSIGNEE,
        "--workspace",
        KANBAN_WORKSPACE,
        "--priority",
        str(KANBAN_PRIORITY),
        "--idempotency-key",
        idempotency_key,
        "--max-runtime",
        str(KANBAN_MAX_RUNTIME),
        "--created-by",
        KANBAN_CREATED_BY,
        "--json",
    ]
    if KANBAN_TENANT:
        cmd.extend(["--tenant", KANBAN_TENANT])
    for skill in KANBAN_SKILLS:
        cmd.extend(["--skill", skill])

    completed = subprocess.run(cmd, text=True, capture_output=True, timeout=60)
    if completed.returncode != 0:
        raise HTTPException(
            status_code=502,
            detail={
                "message": "Falha ao criar tarefa no Hermes Kanban",
                "returncode": completed.returncode,
                "stdout": completed.stdout,
                "stderr": completed.stderr,
                "cmd": [cmd[0], *cmd[1:4], "..."],
            },
        )

    parsed: Any
    try:
        parsed = json.loads(completed.stdout)
    except Exception:
        parsed = completed.stdout.strip()

    task_id = None
    if isinstance(parsed, dict):
        task_id = parsed.get("task_id") or parsed.get("id") or pick(parsed, "task", "id")
    return task_id, cmd, parsed


@app.get("/health")
def health() -> dict[str, Any]:
    return {
        "status": "ok",
        "assignee": KANBAN_ASSIGNEE,
        "board": KANBAN_BOARD,
        "allowed_actions": sorted(ALLOWED_ACTIONS),
        "idempotency_mode": IDEMPOTENCY_MODE,
    }


@app.post("/webhook/gitlab", response_model=WebhookResult)
async def gitlab_webhook(
    request: Request,
    x_gitlab_token: Optional[str] = Header(None),
    x_gitlab_event_uuid: Optional[str] = Header(None),
) -> WebhookResult:
    require_secret(x_gitlab_token)

    payload = await request.json()

    if payload.get("object_kind") != "merge_request":
        return WebhookResult(status="ignored", reason="Não é um Merge Request")

    attrs = payload.get("object_attributes") or {}
    action = attrs.get("action")
    if action not in ALLOWED_ACTIONS:
        return WebhookResult(status="ignored", reason=f"Ação '{action}' não requer análise")

    task_id, cmd, output = create_kanban_task(payload, x_gitlab_event_uuid)
    safe_cmd = [cmd[0], "kanban", "--board", KANBAN_BOARD, "create", "..."]
    return WebhookResult(
        status="success",
        task_id=task_id,
        assignee=KANBAN_ASSIGNEE,
        board=KANBAN_BOARD,
        command=safe_cmd,
        kanban_output=output,
    )


if __name__ == "__main__":
    import uvicorn

    host = env_str("HOST", "0.0.0.0")
    port = int(env_str("PORT", "8787"))
    uvicorn.run("app:app", host=host, port=port, reload=False)
