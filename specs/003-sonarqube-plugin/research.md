# Research Findings: SonarQube Hermes Plugin

## 1. Technical Context Clarifications

### Language/Version
**Decision**: Python 3.10+
**Rationale**: Aligns with the existing `gitlab-integration` plugin and the standard Hermes Agent runtime environment.

### Primary Dependencies
**Decision**: Standard library `urllib` or `requests` for API calls; Hermes Agent SDK for tool registration.
**Rationale**: `requests` simplifies HTTP interactions, pagination, and error handling compared to `urllib`. It is standard in the Python ecosystem.
**Alternatives considered**: `httpx` for async, but Hermes Agent tools are typically synchronous in their definitions unless specified otherwise. We will use `requests` as it's the de-facto standard.

### Storage
**Decision**: N/A
**Rationale**: The plugin acts as a pass-through proxy to the SonarQube API. No local persistence is required.

### Testing
**Decision**: `pytest` with `responses` or `unittest.mock` for mocking SonarQube API.
**Rationale**: Standard, widely-adopted testing framework in the Python ecosystem.

### Target Platform
**Decision**: Hermes Agent environment (Linux/Docker).
**Rationale**: Must be compatible with the environment where Hermes runs.

### Project Type
**Decision**: Hermes Agent Plugin (Library/Module).
**Rationale**: Specifically requested by the user.

### Performance Goals
**Decision**: API responses under 5 seconds.
**Rationale**: Matches the SC-001 success criteria.

### Constraints
**Decision**: Network must allow access to SonarQube. Must handle pagination up to reasonable limits (e.g. 50 items/page).
**Rationale**: Required to fulfill SC-002 and handle large projects gracefully.

### Scale/Scope
**Decision**: Support typical SonarQube projects (up to thousands of issues) using pagination.
**Rationale**: Ensure the agent isn't overwhelmed by massive JSON payloads by capping or paginating issue lists.

## 2. API Endpoints (SonarQube v25.8+)

- **List Projects**: `/api/projects/search` (or `/api/components/search` with `qualifiers=TRK`).
- **Project Metrics**: `/api/measures/component?component={project_key}&metricKeys=coverage,bugs,vulnerabilities,code_smells,sqale_index,duplicated_lines_density`.
- **Quality Gates**: `/api/qualitygates/project_status?projectKey={project_key}`.
- **Issues**: `/api/issues/search?componentKeys={project_key}&ps=50&p={page}`.

## 3. Environment Variables
- `SONARQUBE_URL`: The base URL of the SonarQube instance.
- `SONARQUBE_TOKEN`: User token for authentication.

## 4. MCP Server Reference
- The `sonarqube-mcp-server` repository is written in Java and exposes similar tools (`SearchMyProjectsTool`, `GetComponentMeasuresTool`, `SearchIssuesTool`, `ProjectStatusTool`). Our Python plugin will map exactly to these capabilities but natively within the Hermes ecosystem.
