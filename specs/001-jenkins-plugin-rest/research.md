# Research: Jenkins Integration Plugin for Hermes

## Decisions

### Architecture
- **Structure**: Follow the standard Hermes plugin layout:
    - `plugin.yaml`: Manifest.
    - `__init__.py`: Plugin entry point with `register(ctx)` function.
    - `schemas.py`: Tool definitions (JSON Schema).
    - `tools.py`: Tool handlers (REST and CLI).
    - `data/`: Directory for Groovy scripts (`.groovy`).
- **Communication**: REST via `requests` and CLI via `subprocess` calling `jenkins_cli`.
- **Predefined Scripts**: Scripts from `ref-skills` will be stored in the `data/` folder.

### Hermes Integration
- **Tool Registration**: Use `ctx.register_tool(name, toolset="jenkins", schema, handler)`.
- **Skill Registration**: Use `ctx.register_skill("jenkins-integration", path_to_skill)`.
- **Hooks**: Implement a `post_tool_call` hook for logging activity to the console.
- **Data Access**: Use `Path(__file__).parent / "data"` to locate Groovy scripts within the plugin.

## Comparison: REST vs CLI (Summary)
- REST: Monitoring, builds, and Groovy execution (fast, JSON).
- CLI: XML configuration, atomic copy/reload (native, reliable).

## Rationale
- Using the native Hermes registration methods ensures full compatibility with the agent's reasoning engine.
- Storing scripts in a `data/` folder follows the recommended pattern for external assets.
