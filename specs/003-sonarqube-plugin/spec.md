# Feature Specification: SonarQube Hermes Plugin

**Feature Branch**: `[003-sonarqube-plugin]`

**Created**: 2026-05-15

**Status**: Draft

**Input**: User description: "Quero que crie um plugin do hermes para conectar com o sonarqube, devolver metricas, cobertura de codigo, listar e consultar projetos, listar e consultar quality gates, listar/consultar issues, meu servidor tem a versao v25.8.0.112029, o arquivo @docapiv1.html contem toda documentação relevante da api. A pasta sonarqube-mcp-server contem o projeto do servidor mcp oficial do sonarqube. Use isso como base para criar o plugin. Para consultar exemplo de plugin pode usar o projeto da pasta gitlab-integration."

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Connect and List Projects (Priority: P1)

As a user, I want to list available projects in my SonarQube instance so that I can find the target projects for my analysis.

**Why this priority**: Discovering projects is the foundational step before any analysis or metric retrieval can occur.

**Independent Test**: Can be fully tested by successfully returning a list of projects from the configured SonarQube instance.

**Acceptance Scenarios**:

1. **Given** a valid SonarQube connection, **When** the user requests a list of projects, **Then** the system returns a formatted list of available projects.
2. **Given** a project key, **When** the user requests project details, **Then** the system returns the specific project's information.

---

### User Story 2 - Retrieve Code Coverage and Metrics (Priority: P1)

As a user, I want to retrieve code coverage and other quality metrics for a specific project so that I can understand its current health status.

**Why this priority**: Code coverage and primary metrics are the main indicators of code quality that users need to monitor.

**Independent Test**: Can be fully tested by querying metrics for a known project and verifying the returned values match the server.

**Acceptance Scenarios**:

1. **Given** a valid project key, **When** the user requests metrics, **Then** the system returns key metrics including code coverage.

---

### User Story 3 - Consult Quality Gates (Priority: P2)

As a user, I want to check the quality gate status of projects so that I can determine if they pass or fail our organizational standards.

**Why this priority**: Quality gates provide a summarized pass/fail status which is critical for deployment decisions.

**Independent Test**: Can be fully tested by checking the quality gate of a project and verifying its status (e.g., OK, ERROR).

**Acceptance Scenarios**:

1. **Given** a valid project key, **When** the user requests the quality gate status, **Then** the system returns whether the project passes or fails its quality gate criteria.

---

### User Story 4 - List and Consult Issues (Priority: P2)

As a user, I want to retrieve code smells, vulnerabilities, and bugs (issues) so that I can prioritize fixes.

**Why this priority**: Detailed issue tracking is necessary for developers to actively improve the code base.

**Independent Test**: Can be fully tested by fetching issues for a project and ensuring bugs, vulnerabilities, and code smells are correctly listed.

**Acceptance Scenarios**:

1. **Given** a valid project key, **When** the user requests a list of issues, **Then** the system returns a detailed list of current issues categorized by type.

### Edge Cases

- What happens when the configured SonarQube server is unreachable?
- How does the system handle a request for a project key that does not exist?
- How does the system handle projects with zero issues or no coverage data?
- How are pagination limits handled when a project has thousands of issues?

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: System MUST allow users to connect to a SonarQube v25.8+ server.
- **FR-002**: System MUST allow listing available SonarQube projects.
- **FR-003**: System MUST allow retrieving specific details of a SonarQube project by its key.
- **FR-004**: System MUST retrieve and display project code coverage data.
- **FR-005**: System MUST retrieve and display general code quality metrics (e.g., technical debt, duplicated lines) for a given project.
- **FR-006**: System MUST retrieve the Quality Gate status for a specified project.
- **FR-007**: System MUST list specific code issues (bugs, vulnerabilities, code smells) for a given project.

### Key Entities

- **Project**: Represents a codebase analyzed by SonarQube. Key attributes: key, name, description.
- **Metric**: Represents a specific measurement (e.g., coverage percentage, number of bugs).
- **Quality Gate**: Represents the pass/fail status based on defined conditions.
- **Issue**: Represents a specific finding in the code (bug, vulnerability, code smell) with attributes like severity, status, and message.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: Users can successfully retrieve project metrics in under 5 seconds.
- **SC-002**: The tool handles pagination gracefully, returning up to a defined limit of issues (e.g., 50 per page) without timing out.
- **SC-003**: 100% of the returned data (projects, metrics, issues, quality gates) accurately matches the source SonarQube server.
- **SC-004**: Users are provided with clear, actionable error messages when a project is not found or the server is unreachable.

## Assumptions

- Users have proper authentication credentials configured via the `SONARQUBE_URL` and `SONARQUBE_TOKEN` environment variables.
- The target SonarQube server version is compatible with the capabilities being implemented (specifically targeting v25.8+).
- The network environment allows outgoing requests from the Hermes agent to the SonarQube server.
- The `sonarqube-mcp-server` repository provided serves as an appropriate functional reference for the API interactions.
 reference for the API interactions.
