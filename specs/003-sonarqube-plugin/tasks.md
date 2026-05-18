---
description: "Task list template for feature implementation"
---

# Tasks: SonarQube Hermes Plugin

**Input**: Design documents from `/specs/003-sonarqube-plugin/`

**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: Test-First (TDD) approach will be used per Constitution rules.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [X] T001 Create project structure (`sonarqube-integration/skills/sonarqube-integration/`, `tests/unit/`)
- [X] T002 Initialize `sonarqube-integration/__init__.py` skeleton

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

- [X] T003 Setup Pytest fixtures and mock framework in `tests/conftest.py`
- [X] T004 [P] Implement `sonarqube-integration/plugin.yaml` metadata (base definition)
- [X] T005 [P] Create `sonarqube-integration/client.py` base SonarQube REST client (auth, error handling)
- [X] T006 [P] Create `sonarqube-integration/schemas.py` skeleton

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Connect and List Projects (Priority: P1) 🎯 MVP

**Goal**: List available projects in my SonarQube instance.

**Independent Test**: Can be fully tested by successfully returning a list of projects from the configured SonarQube instance.

### Tests for User Story 1 ⚠️

- [X] T007 [P] [US1] Write failing test for `search_projects` schema in `tests/unit/test_schemas.py`
- [X] T008 [P] [US1] Write failing tests for client project fetching in `tests/unit/test_client.py`
- [X] T009 [P] [US1] Write failing tests for `search_projects` tool handler in `tests/unit/test_tools.py`

### Implementation for User Story 1

- [X] T010 [P] [US1] Define `Project` output models/schemas and `search_projects` input schema in `sonarqube-integration/schemas.py`
- [X] T011 [US1] Implement `search_projects` logic in `sonarqube-integration/client.py`
- [X] T012 [US1] Implement `search_projects` tool handler in `sonarqube-integration/tools.py`
- [X] T013 [US1] Register `search_projects` tool in `sonarqube-integration/__init__.py` and `plugin.yaml`

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - Retrieve Code Coverage and Metrics (Priority: P1)

**Goal**: Retrieve code coverage and other quality metrics for a specific project.

**Independent Test**: Can be fully tested by querying metrics for a known project and verifying the returned values match the server.

### Tests for User Story 2 ⚠️

- [X] T014 [P] [US2] Write failing test for `get_project_metrics` schema in `tests/unit/test_schemas.py`
- [X] T015 [P] [US2] Write failing tests for client metrics fetching in `tests/unit/test_client.py`
- [X] T016 [P] [US2] Write failing tests for `get_project_metrics` tool handler in `tests/unit/test_tools.py`

### Implementation for User Story 2

- [X] T017 [P] [US2] Define `Measure` and `ComponentMeasures` schemas and `get_project_metrics` input schema in `sonarqube-integration/schemas.py`
- [X] T018 [US2] Implement `get_project_metrics` logic in `sonarqube-integration/client.py`
- [X] T019 [US2] Implement `get_project_metrics` tool handler in `sonarqube-integration/tools.py`
- [X] T020 [US2] Register `get_project_metrics` tool in `sonarqube-integration/__init__.py` and `plugin.yaml`

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 3 - Consult Quality Gates (Priority: P2)

**Goal**: Check the quality gate status of projects.

**Independent Test**: Can be fully tested by checking the quality gate of a project and verifying its status.

### Tests for User Story 3 ⚠️

- [X] T021 [P] [US3] Write failing test for `get_quality_gate_status` schema in `tests/unit/test_schemas.py`
- [X] T022 [P] [US3] Write failing tests for client quality gate fetching in `tests/unit/test_client.py`
- [X] T023 [P] [US3] Write failing tests for `get_quality_gate_status` tool handler in `tests/unit/test_tools.py`

### Implementation for User Story 3

- [X] T024 [P] [US3] Define `QualityGateStatus` schemas and `get_quality_gate_status` input schema in `sonarqube-integration/schemas.py`
- [X] T025 [US3] Implement `get_quality_gate_status` logic in `sonarqube-integration/client.py`
- [X] T026 [US3] Implement `get_quality_gate_status` tool handler in `sonarqube-integration/tools.py`
- [X] T027 [US3] Register `get_quality_gate_status` tool in `sonarqube-integration/__init__.py` and `plugin.yaml`

**Checkpoint**: All user stories up to US3 should now be independently functional

---

## Phase 6: User Story 4 - List and Consult Issues (Priority: P2)

**Goal**: Retrieve code smells, vulnerabilities, and bugs (issues).

**Independent Test**: Can be fully tested by fetching issues for a project and ensuring bugs, vulnerabilities, and code smells are correctly listed.

### Tests for User Story 4 ⚠️

- [X] T028 [P] [US4] Write failing test for `search_issues` schema in `tests/unit/test_schemas.py`
- [X] T029 [P] [US4] Write failing tests for client issues fetching (incl. pagination) in `tests/unit/test_client.py`
- [X] T030 [P] [US4] Write failing tests for `search_issues` tool handler in `tests/unit/test_tools.py`

### Implementation for User Story 4

- [X] T031 [P] [US4] Define `Issue` output schemas and `search_issues` input schema in `sonarqube-integration/schemas.py`
- [X] T032 [US4] Implement `search_issues` logic in `sonarqube-integration/client.py`
- [X] T033 [US4] Implement `search_issues` tool handler in `sonarqube-integration/tools.py`
- [X] T034 [US4] Register `search_issues` tool in `sonarqube-integration/__init__.py` and `plugin.yaml`

**Checkpoint**: All user stories should now be independently functional

---

## Phase N: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [X] T035 Create `sonarqube-integration/skills/sonarqube-integration/SKILL.md` (Natural language configuration mapping tools to use cases)
- [X] T036 Refine logging across all `tools.py` handler functions
- [X] T037 Validate error handling for unreachable server or invalid project keys

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3+)**: All depend on Foundational phase completion
  - User stories can then proceed in parallel (if staffed)
  - Or sequentially in priority order (P1 → P2 → P3)
- **Polish (Final Phase)**: Depends on all desired user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (P2)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 3 (P3)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 4 (P4)**: Can start after Foundational (Phase 2) - No dependencies on other stories

### Within Each User Story

- Tests MUST be written and FAIL before implementation
- Schemas before Client methods
- Client methods before Tool handlers
- Tool handlers before Registration

### Parallel Opportunities

- All Setup tasks marked [P] can run in parallel
- All Foundational tasks marked [P] can run in parallel (within Phase 2)
- Once Foundational phase completes, all user stories can start in parallel
- All tests for a user story marked [P] can run in parallel
- Schemas definitions marked [P] can run in parallel with client tests

---

## Parallel Example: User Story 1

```bash
# Launch all tests for User Story 1 together:
Task: "Write failing test for search_projects schema in tests/unit/test_schemas.py"
Task: "Write failing tests for client project fetching in tests/unit/test_client.py"
Task: "Write failing tests for search_projects tool handler in tests/unit/test_tools.py"
```

---

## Implementation Strategy

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready
2. Add User Story 1 → Test independently → Deliver search project capabilities (MVP!)
3. Add User Story 2 → Test independently → Deliver metrics capabilities
4. Add User Story 3 → Test independently → Deliver quality gate capabilities
5. Add User Story 4 → Test independently → Deliver issue tracking capabilities
6. Each story adds value without breaking previous stories
