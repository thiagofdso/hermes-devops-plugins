# Feature Specification: gitlab-integration

**Feature Branch**: `002-gitlab-integration`

**Created**: 2026-05-14

**Status**: Draft

**Input**: User description: "quero um novo plugin para o hermes chamado gitlab-integration, usando como modelo o plugin .worktrees/001-jenkins-rest-plugin/jenkins-integration, consulte tambem a doc @hermes-doc.md para detalhes de como construir um plugin e consulte o projeto da pasta langchain-gitlab para identificar as tools que quero ele um agente langchain que já possui tools, preciso que voce porte para o padrao do plugin do hermes"

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Project Exploration (Priority: P1)

As a developer, I want to search and list GitLab repositories and groups so that I can identify the projects I need to work on.

**Why this priority**: Essential for any further action; users must be able to find their projects.

**Independent Test**: Can be fully tested by calling `list_repositories` or `list_groups` and verifying that the agent returns a list of items from the GitLab instance.

**Acceptance Scenarios**:

1. **Given** a valid GitLab connection, **When** the user asks to "list my repositories", **Then** the system returns a list of accessible projects with their IDs and names.
2. **Given** a search term, **When** the user asks to "search for repositories named 'api'", **Then** the system returns only repositories matching that term.

---

### User Story 2 - Code and File Access (Priority: P1)

As a developer, I want to list files and read their content from a specific repository so that I can understand the codebase or extract information.

**Why this priority**: Core functionality for a coding agent to interact with a remote repository.

**Independent Test**: Can be tested by providing a repository ID and file path, and verifying that the agent returns the correct file content.

**Acceptance Scenarios**:

1. **Given** a repository ID, **When** the user asks to "list files in the root directory", **Then** the system returns a list of files and folders.
2. **Given** a file path and branch, **When** the user asks to "get content of README.md", **Then** the system returns the raw text content of that file.

---

### User Story 3 - Branch and Merge Request Management (Priority: P2)

As a developer, I want to create branches and manage Merge Requests (create, list, approve, merge) so that I can participate in the development workflow.

**Why this priority**: Enables the agent to perform write operations and contribute to the PR/MR lifecycle.

**Independent Test**: Can be tested by creating a branch and then a Merge Request, verifying their existence in the GitLab UI.

**Acceptance Scenarios**:

1. **Given** a repository and source branch, **When** the user asks to "create a branch named 'feature-xyz'", **Then** the system creates the branch successfully.
2. **Given** a source and target branch, **When** the user asks to "create a merge request titled 'New Feature'", **Then** the system creates the MR and returns its ID.

---

### Edge Cases

- **Authentication Failure**: What happens when the GitLab token is invalid or expired? The system should return a clear error message indicating an authentication problem.
- **Rate Limiting**: How does the system handle GitLab API rate limits? It should ideally wait or inform the user about the limitation.
- **Large Files**: What happens when a user tries to get the content of a very large file? The system should handle truncation or provide a warning.
- **Permissions**: How does the system handle actions for which the user lacks permissions (e.g., merging an MR)? It should return the specific error from GitLab.

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: System MUST allow listing and searching for repositories (projects) and groups.
- **FR-002**: System MUST allow listing repository files and directories recursively or at a specific path.
- **FR-003**: System MUST allow retrieving the raw content of files from a repository for a given ref (branch/tag/commit).
- **FR-004**: System MUST allow creating and listing branches in a repository.
- **FR-005**: System MUST allow creating, listing, approving, merging, and closing Merge Requests.
- **FR-006**: System MUST allow retrieving the changes (diffs) associated with a Merge Request.
- **FR-007**: System MUST allow checking user permissions and listing project members.
- **FR-008**: System MUST authenticate with GitLab using a Private Token provided via environment variables.

### Key Entities *(include if feature involves data)*

- **Repository (Project)**: Represents a GitLab project, including its ID, name, path, and web URL.
- **Group**: Represents a GitLab group, containing projects and subgroups.
- **Branch**: A specific version of the code in a repository.
- **Merge Request**: A request to merge changes from a source branch to a target branch, including its ID, status, and associated diffs.
- **File**: A document within a repository at a specific path.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: Users can list repositories and receive results in under 2 seconds (excluding network latency).
- **SC-002**: System successfully ports all 20+ tools identified in the `langchain-gitlab` project to the Hermes plugin format.
- **SC-003**: 100% of GitLab API errors are caught and returned as user-friendly JSON messages rather than crashing the plugin.
- **SC-004**: Users can successfully create a Merge Request and receive the MR ID in a single turn.

## Assumptions

- **GitLab Instance**: Users have access to a GitLab instance (SaaS or Self-managed) with a valid API v4.
- **Credentials**: `GITLAB_URL` and `GITLAB_TOKEN` are configured as environment variables.
- **Connectivity**: The environment where Hermes is running has network access to the GitLab instance.
- **SSL**: Self-signed certificates can be handled (optional, based on `VERIFY_SSL` setting).
