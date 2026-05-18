# Data Model: SonarQube Hermes Plugin

The plugin interacts with the SonarQube API and maps its responses to standard JSON objects to be returned to the Hermes Agent.

## Entities

### Project
Represents a codebase analyzed by SonarQube.
- `key` (String): Unique identifier of the project.
- `name` (String): Display name of the project.
- `description` (String, Optional): Project description.
- `lastAnalysisDate` (String): Timestamp of the last SonarQube scan.

### Measure
Represents a specific metric for a project.
- `metric` (String): The key of the metric (e.g., `coverage`, `bugs`).
- `value` (String/Float): The current value of the metric.
- `bestValue` (Boolean, Optional): Whether the value is considered the best possible.

### ComponentMeasures
Wrapper for the metrics of a component.
- `component` (Object): Basic project info (key, name).
- `measures` (List[Measure]): The requested metrics and their values.

### QualityGateStatus
Represents the pass/fail status of a project.
- `status` (String): Overall status (`OK`, `ERROR`, `WARN`, `NONE`).
- `conditions` (List[Object]): Individual gate conditions and whether they passed or failed.

### Issue
Represents a specific finding in the code.
- `key` (String): Unique issue identifier.
- `rule` (String): The rule that triggered the issue (e.g., `java:S106`).
- `severity` (String): e.g., `INFO`, `MINOR`, `MAJOR`, `CRITICAL`, `BLOCKER`.
- `component` (String): The file where the issue is located.
- `message` (String): Description of the issue.
- `line` (Integer, Optional): Line number.
- `type` (String): `BUG`, `VULNERABILITY`, `CODE_SMELL`.
- `status` (String): `OPEN`, `RESOLVED`, etc.

## Validation Rules
- `projectKey` is a required parameter for metrics, quality gates, and issues endpoints.
- Pagination parameters (`p` for page, `ps` for page size) must be positive integers, with `ps` typically bounded by 500 (SonarQube API limit).
