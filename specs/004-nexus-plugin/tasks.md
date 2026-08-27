# Tasks: Nexus Plugin

**Input**: Design documents from `/specs/004-nexus-plugin/`

**Prerequisites**: plan.md, spec.md, research.md, data-model.md, contracts/

**Tests**: Unit tests using `pytest` are included to ensure reliability and verify the "insecure" connection requirement.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [x] T001 Create project structure `nexus_integration/skills/nexus-integration/`
- [x] T002 [P] Create `nexus_integration/plugin.yaml` with name, version, and requirements
- [x] T003 [P] Create `nexus_integration/skills/nexus-integration/SKILL.md` with usage guide
- [x] T004 Configure environment variable templates in `.env.example`

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [x] T005 [P] Implement `NexusClient` base with authentication and `verify=False` in `nexus_integration/client.py`
- [x] T006 [P] Define `schemas.py` for repository and search tools in `nexus_integration/schemas.py`
- [x] T007 [P] Create `nexus_integration/__init__.py` with `register(ctx)` skeleton
- [x] T008 [P] Setup base test class and mock responses in `tests/unit/test_nexus_client.py`

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Repository Management (Priority: P1) 🎯 MVP

**Goal**: List and verify registered repositories.

**Independent Test**: Run `nexus_list_repositories` and verify it returns a list of repositories matching the Nexus API format.

### Implementation for User Story 1

- [x] T009 [P] [US1] Add `list_repositories` method to `NexusClient` in `nexus_integration/client.py`
- [x] T010 [P] [US1] Create `list_repositories` tool handler in `nexus_integration/tools.py`
- [x] T011 [US1] Register `nexus_list_repositories` tool in `nexus_integration/__init__.py`
- [x] T012 [P] [US1] Add unit test for repository listing in `tests/unit/test_nexus_tools.py`

**Checkpoint**: User Story 1 fully functional and testable independently.

---

## Phase 4: User Story 2 - Dependency Verification (Priority: P2)

**Goal**: Check if a specific component/dependency exists in a repository.

**Independent Test**: Use `nexus_search_components` with `maven.groupId` and `maven.artifactId` to find a specific artifact.

### Implementation for User Story 2

- [x] T013 [P] [US2] Add `search_components` method to `NexusClient` in `nexus_integration/client.py`
- [x] T014 [P] [US2] Create `search_components` tool handler with data filtering in `nexus_integration/tools.py`
- [x] T015 [US2] Register `nexus_search_components` tool in `nexus_integration/__init__.py`
- [x] T016 [P] [US2] Add unit test for component search in `tests/unit/test_nexus_tools.py`

**Checkpoint**: User Story 2 fully functional and testable independently.

---

## Phase 5: User Story 3 - Artifact Upload Validation (Priority: P3)

**Goal**: Confirm that a recent artifact upload was successful and get metadata.

**Independent Test**: Use `nexus_search_assets` to locate a specific file and verify its MD5/SHA checksums.

### Implementation for User Story 3

- [x] T017 [P] [US3] Add `search_assets` method to `NexusClient` in `nexus_integration/client.py`
- [x] T018 [P] [US3] Create `search_assets` tool handler in `nexus_integration/tools.py`
- [x] T019 [US3] Register `nexus_search_assets` tool in `nexus_integration/__init__.py`
- [x] T020 [P] [US3] Add unit test for asset search and metadata in `tests/unit/test_nexus_tools.py`

**Checkpoint**: User Story 3 fully functional and testable independently.

---

## Phase 6: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [x] T021 [P] Implement `nexus_get_repository` and `nexus_list_components` for deeper exploration in `nexus_integration/tools.py`
- [x] T022 [P] Finalize `Nexus Integration` skill instructions and examples in `nexus_integration/skills/nexus-integration/SKILL.md`
- [x] T023 Add audit logging to all tool calls in `nexus_integration/__init__.py`
- [x] T024 Run `quickstart.md` validation prompts to ensure the agent uses tools correctly
- [x] T025 [P] Cleanup and docstring updates in `nexus_integration/`

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies.
- **Foundational (Phase 2)**: Depends on Phase 1. `NexusClient` is the base for all tools.
- **User Stories (Phase 3+)**: All depend on Phase 2. US1, US2, and US3 are functionally independent but follow priority order.
- **Polish (Final Phase)**: Depends on all user stories.

### Parallel Opportunities

- T002, T003 can run in parallel.
- T005, T006, T008 can run in parallel (client, schemas, and test setup).
- Once `NexusClient` methods (T009, T013, T017) are ready, handlers and tests for different stories can be developed in parallel.

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Setup and Foundation.
2. Complete Repository Management (US1).
3. **STOP and VALIDATE**: List repositories in a real/mock Nexus instance.

### Incremental Delivery

1. Foundation -> Core connectivity established.
2. US1 -> Repository visibility.
3. US2 -> Component search capability (GAV validation).
4. US3 -> Asset level validation (Files, Checksums).
5. Polish -> Audit hooks and skill refinements.
