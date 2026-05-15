# Tasks: Jenkins Integration Plugin

## Phase 1: Setup & Infrastructure
- [x] T001 Create plugin directory structure `jenkins-integration/` with `data/` subfolder
- [x] T002 Create `jenkins-integration/plugin.yaml` manifest
- [x] T003 [P] Copy all `.groovy` scripts from `ref-skills/jenkins-rest/scripts/` to `jenkins-integration/data/`
- [x] T004 Implement base `JenkinsClient` in `jenkins-integration/client.py` handling `requests` (REST) and `subprocess` (CLI)
- [x] T005 [P] Implement `jenkins_cli` wrapper in `jenkins-integration/client.py` to match the environment's function

## Phase 2: Foundational Logic
- [x] T006 Implement `convert_path` helper in `jenkins-integration/client.py` for nested REST job paths
- [x] T007 Implement `ScriptHelper` in `jenkins-integration/client.py` for loading and templating Groovy scripts from `data/`
- [x] T008 [P] Create `jenkins-integration/schemas.py` with all tool schemas from `contracts/tool_schemas.json`

## Phase 3: User Story 1 - Configuration Management (CLI)
- [x] T009 [US1] Implement `jenkins_get_job_xml` handler in `jenkins-integration/tools.py` using CLI
- [x] T010 [US1] Implement `jenkins_update_job` handler in `jenkins-integration/tools.py` using CLI
- [x] T011 [US1] Implement `jenkins_copy_job` handler in `jenkins-integration/tools.py` using CLI
- [x] T012 [P] [US1] Create unit tests for CLI-based tools in `jenkins-integration/tests/test_cli_tools.py`

## Phase 4: User Story 2 & 3 - Monitoring & Administration (REST/Groovy)
- [x] T013 [US2] Implement `jenkins_list_jobs` handler in `jenkins-integration/tools.py` using REST
- [x] T014 [US3] Implement `jenkins_run_script` handler in `jenkins-integration/tools.py` using REST
- [x] T015 [US3] Implement `jenkins_stop_build` handler in `jenkins-integration/tools.py` using `pararJob.groovy`
- [x] T016 [US3] Implement `jenkins_list_jobs_recursive` handler using `listarStatusJobs.groovy`
- [x] T017 [US3] Implement `jenkins_bulk_update_status` handler using `atualizarStatusPipelines.groovy`
- [x] T018 [US3] Implement `jenkins_bulk_update_credentials` handler using `atualizarCredencialPipelines.groovy`
- [x] T019 [P] [US2] [US3] Create unit tests for REST/Groovy tools in `jenkins-integration/tests/test_rest_tools.py`

## Phase 5: Skill & Final Polish
- [x] T020 Create `jenkins-integration/skill.md` with unified tool guidance (REST vs CLI, paths, security)
- [x] T021 Implement `register(ctx)` in `jenkins-integration/__init__.py` to wire tools, skill, and `post_tool_call` hook
- [x] T022 [P] Implement `post_tool_call` audit hook in `jenkins-integration/__init__.py`
- [x] T023 Final verification of all user scenarios in the Hermes environment

## Implementation Strategy
- **MVP First**: Focus on `Phase 1` and `Phase 3` (US1) to enable XML configuration management.
- **Incremental Delivery**: Add Monitoring and Groovy scripts in `Phase 4`.
- **Polish**: Finalize with the registered Skill and Audit hooks in `Phase 5`.

## Dependencies
- US1 (CLI) depends on `JenkinsClient` infrastructure (T004-T005).
- US3 (Groovy) depends on `ScriptHelper` (T007).
- All tools depend on `schemas.py` (T008).
