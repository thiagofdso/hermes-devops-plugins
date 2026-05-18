---
name: sonarqube-integration
description: Expert in retrieving code metrics, coverage, and issues from SonarQube instances.
version: 1.1.0
---

# SonarQube Integration

This skill enables the agent to interact with SonarQube to monitor code quality, security vulnerabilities, and test coverage.

## Tool Guide

### 1. Project Discovery
Use `search_projects` when you need to find the correct project key.
- **`query`**: Optional search string.
- *Best for*: Finding which project to analyze when only a partial name is known.

### 2. High-Level Metrics
Use `get_project_metrics` for a quick health check.
- **`project_key`**: The unique identifier of the project.
- *Returns*: Coverage %, Bugs, Vulnerabilities, Code Smells, Technical Debt (sqale), and Duplication %.

### 3. Quality Gates
Use `get_quality_gate_status` to verify if a project meets organizational standards.
- **`project_key`**: The unique identifier.
- *Best for*: Pre-deployment checks or verifying if a feature branch is ready for merge.

### 4. Detailed Issue Analysis
Use `search_issues` to list specific findings.
- **`project_key`**: The unique identifier.
- **`issue_types`**: Optional (e.g., `BUG`, `VULNERABILITY`, `CODE_SMELL`).
- **`statuses`**: Optional (e.g., `OPEN`, `RESOLVED`, `CLOSED`). Use `statuses='OPEN'` to focus on active work.
- **`page_size`**: Number of results (default 50).

### 5. Quick Statistics
Use `get_issue_count` to get volume data without listing every item.
- **`project_key`**: The unique identifier.
- **`statuses`**: Use `statuses='OPEN'` to count pending tasks.
- *Best for*: Reporting and progress tracking.

### 6. Granular Coverage
Use `get_coverage_by_file` to identify specific areas lacking tests.
- **`project_key`**: The unique identifier.
- *Best for*: Guiding developers on where to add unit tests.

## Rules & Best Practices

- **Auth**: Always ensure `SONARQUBE_URL` and `SONARQUBE_TOKEN` are set in the environment.
- **Filtering**: When the user asks for "pendencies" or "active bugs", always use `statuses='OPEN'`.
- **Pagination**: For projects with thousands of issues, use small `page_size` or specific `issue_types` to avoid overwhelming the context window.
- **Identification**: If a tool returns "Insufficient privileges", advise the user to check their token permissions (needs "Browse" access).
- **Error handling**: If any SonarQube tool returns an error, surface the error to the user explicitly and stop; do not silently work around it or continue as if the call succeeded.
- **Transparency**: When a tool call fails, include the exact failing operation and the error text in the handoff so the user can decide the next step.
