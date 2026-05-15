# Implementation Plan: Jenkins Integration Plugin

## Technical Context

### Core Technology
- **REST/CLI Unified Access**: Python classes para abstrair a complexidade.
- **Hermes SDK**: Foco no registro de ferramentas e skill.

### File Structure (Planned)
(Mantido conforme anterior)

## Phase 0: Research & Discovery
- [x] Review `hermes-doc.md`.
- [x] Map scripts to `data/` folder.
- [x] Analyze `ref-skills` to extract logic for the new tools.

## Phase 1: Design & Contracts
- [x] Update data-model and schemas for dual-mode.
- [x] Finalize `tool_schemas.json`.
- [ ] Draft `skill.md` as a user guide for the **plugin tools** (not raw APIs).

## Phase 2: Implementation (Summary)
1. **Infrastructure**: Implement `JenkinsClient` e `ScriptHelper`.
2. **Tools**: Implementar os handlers para todas as ferramentas definidas no `tool_schemas.json`.
3. **Skill & Registration**: 
    - Criar `skill.md` detalhando o uso das ferramentas criadas.
    - Registrar ferramentas e skill no Hermes.
4. **Validation**: Testar o ciclo completo de uso das ferramentas.
