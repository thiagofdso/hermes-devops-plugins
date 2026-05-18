# Tool Contracts: SonarQube Hermes Plugin

The plugin will expose the following tools to the Hermes Agent environment:

## `search_projects`
Searches for projects in SonarQube.
- **Input schema**:
  ```json
  {
    "query": { "type": "string", "description": "Optional search string to filter projects." }
  }
  ```
- **Output schema**: List of `Project` objects.

## `get_project_metrics`
Retrieves code coverage and other quality metrics for a project.
- **Input schema**:
  ```json
  {
    "project_key": { "type": "string", "description": "The unique key of the SonarQube project." }
  }
  ```
- **Output schema**: `ComponentMeasures` object containing the requested metrics (`coverage`, `bugs`, `vulnerabilities`, `code_smells`, `sqale_index`, `duplicated_lines_density`).

## `get_quality_gate_status`
Checks the quality gate status of a project.
- **Input schema**:
  ```json
  {
    "project_key": { "type": "string", "description": "The unique key of the SonarQube project." }
  }
  ```
- **Output schema**: `QualityGateStatus` object.

## `search_issues`
Retrieves code smells, vulnerabilities, and bugs for a project.
- **Input schema**:
  ```json
  {
    "project_key": { "type": "string", "description": "The unique key of the SonarQube project." },
    "issue_types": { "type": "string", "description": "Comma-separated list of issue types (e.g., BUG, VULNERABILITY, CODE_SMELL)." },
    "page": { "type": "integer", "description": "Page number (1-based, default 1)." },
    "page_size": { "type": "integer", "description": "Number of issues per page (default 50)." }
  }
  ```
- **Output schema**: Paginated list of `Issue` objects.
