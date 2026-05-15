# Tasks: gitlab-integration

**Input**: Design documents from `/specs/002-gitlab-integration/`

**Prerequisites**: plan.md, spec.md, research.md, data-model.md, contracts/

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [x] T001 Create project structure: `gitlab-integration/`, `gitlab-integration/skills/`
- [x] T002 Create `gitlab-integration/plugin.yaml` with manifest and `requires_env` (GITLAB_URL, GITLAB_TOKEN)
- [x] T003 [P] Create `gitlab-integration/skills/gitlab-integration/SKILL.md` with base plugin documentation

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

- [x] T004 Create `gitlab-integration/client.py` with `GitLabClient` class handling REST sessions and auth
- [x] T005 [P] Implement `_request`, `get`, `post`, `put`, `delete` methods in `gitlab-integration/client.py`
- [x] T006 [P] Implement `get_raw` method in `gitlab-integration/client.py` for plain text responses
- [x] T007 Initialize `gitlab-integration/tools.py` with client instantiation and logger setup
- [x] T008 Initialize `gitlab-integration/schemas.py` for tool definitions
- [x] T009 Create `gitlab-integration/__init__.py` with standard `register(ctx)` function

**Checkpoint**: Foundation ready - client can communicate with GitLab.

---

## Phase 3: User Story 1 - Project Exploration (Priority: P1) 🎯 MVP

**Goal**: Search and list GitLab repositories and groups.

**Independent Test**: Successfully list projects and groups using `list_repositories` and `list_groups`.

### Implementation for User Story 1

- [x] T010 [P] [US1] Define `LIST_REPOSITORIES` and `LIST_REPOSITORIES_SEARCH` schemas in `gitlab-integration/schemas.py`
- [x] T011 [P] [US1] Define `LIST_GROUPS` and `LIST_GROUPS_SEARCH` schemas in `gitlab-integration/schemas.py`
- [x] T012 [US1] Implement `list_repositories` and `list_repositories_search` handlers in `gitlab-integration/tools.py`
- [x] T013 [US1] Implement `list_groups` and `list_groups_search` handlers in `gitlab-integration/tools.py`
- [x] T014 [US1] Implement pagination logic in `gitlab-integration/tools.py` for projects and groups
- [x] T015 [US1] Implement data filtering (project/group keys) in `gitlab-integration/tools.py` to minimize LLM context
- [x] T016 [US1] Register exploration tools in `gitlab-integration/__init__.py`

**Checkpoint**: User Story 1 functional - can find projects and groups.

---

## Phase 4: User Story 2 - Code and File Access (Priority: P1)

**Goal**: List files and read their content from a specific repository.

**Independent Test**: Retrieve `README.md` content from a repository ID.

### Implementation for User Story 2

- [x] T017 [P] [US2] Define `LIST_REPOSITORY_FILES` and `GET_RAW_FILE_CONTENT` schemas in `gitlab-integration/schemas.py`
- [x] T018 [P] [US2] Define `SEARCH_FILES_IN_REPOSITORY` schema in `gitlab-integration/schemas.py`
- [x] T019 [US2] Implement `list_repository_files` and `search_files_in_repository` handlers in `gitlab-integration/tools.py`
- [x] T020 [US2] Implement `get_raw_file_content` handler with URL encoding in `gitlab-integration/tools.py`
- [x] T021 [US2] Register file access tools in `gitlab-integration/__init__.py`

**Checkpoint**: User Story 2 functional - can read code from GitLab.

---

## Phase 5: User Story 3 - Branch and Merge Request Management (Priority: P2)

**Goal**: Create branches and manage Merge Requests (create, list, approve, merge).

**Independent Test**: Create a branch and a corresponding MR in a test project.

### Implementation for User Story 3

- [x] T022 [P] [US3] Define schemas for branch tools (list, create, delete, protect) in `gitlab-integration/schemas.py`
- [x] T023 [P] [US3] Define schemas for MR tools (list, get, create, approve, merge, close) in `gitlab-integration/schemas.py`
- [x] T024 [US3] Implement branch management handlers in `gitlab-integration/tools.py`
- [x] T025 [US3] Implement Merge Request lifecycle handlers in `gitlab-integration/tools.py`
- [x] T026 [US3] Implement `get_merge_request_changes` (diff) handler in `gitlab-integration/tools.py`
- [x] T027 [US3] Register branch and MR tools in `gitlab-integration/__init__.py`

**Checkpoint**: User Story 3 functional - can perform write operations and MR lifecycle.

---

## Phase 6: User Story 4 - Permissions and Members (Priority: P3)

**Goal**: Check user permissions and list project members.

**Independent Test**: List members of a project and check a specific user's access level.

### Implementation for User Story 4

- [x] T028 [P] [US4] Define schemas for permission and member tools in `gitlab-integration/schemas.py`
- [x] T029 [US4] Implement user and permission handlers in `gitlab-integration/tools.py`
- [x] T030 [x] [US4] Register permission tools in `gitlab-integration/__init__.py`

---

## Phase 7: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [x] T031 [P] Update `gitlab-integration/skills/gitlab-integration/SKILL.md` with all available tools and examples
- [x] T032 Implement global error handling wrapper for all handlers in `gitlab-integration/tools.py`
- [x] T033 [P] Add debug logging for API requests and responses in `gitlab-integration/client.py`
- [x] T034 Final validation of `plugin.yaml` against `hermes plugins list`

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: Initial structure.
- **Foundational (Phase 2)**: Depends on Setup. BLOCKS all user stories.
- **User Stories (Phases 3-6)**: Depend on Foundational completion.
- **Polish (Phase 7)**: Final cleanup.

### Parallel Opportunities

- T002, T003 (Setup)
- T005, T006 (Client implementation)
- Schemas for different user stories can be defined in parallel.
- Once Phase 2 is complete, US1 and US2 can theoretically start in parallel if independent.

---

## Implementation Strategy

### MVP First (User Story 1 & 2)
The MVP should focus on project discovery and code reading (US1 & US2), as these are the most common read-only operations for an agent.

### Incremental Delivery
1. Foundation (Client + Registry)
2. Read-only tools (Projects, Groups, Files)
3. Write tools (Branches, MRs)
4. Admin/Metadata tools (Permissions, Members)
