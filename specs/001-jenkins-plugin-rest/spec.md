# Feature Specification: Jenkins Integration Plugin (REST & CLI) for Hermes

## Overview

This feature implements a comprehensive Hermes plugin for Jenkins, combining the speed of the REST API for monitoring and scripts with the power of the Jenkins CLI for configuration and administrative tasks. It leverages the patterns from both `jenkins-integration` and `jenkins-cli` reference skills.

## User Scenarios

### Scenario 1: Configuration Management
**User**: Automation Engineer
**Goal**: Update a job's configuration XML.
**Flow**:
1. User: "Hermes, pegue o XML do job 'pipeline-prod'."
2. Hermes: Uses `jenkins_cli get-job` to retrieve the XML.
3. User: "Mude o tempo de retenção para 10 e atualize o job."
4. Hermes: Updates the XML locally and uses `jenkins_cli update-job` to apply changes.

### Scenario 2: Job Migration/Cloning
**User**: DevOps Lead
**Goal**: Clone a template job to a new project.
**Flow**:
1. User: "Clone o job 'template-java' para 'projeto-alfa/backend'."
2. Hermes: Uses `jenkins_cli copy-job` to perform an atomic clone.
3. Hermes: Verifies the new job status via REST.

### Scenario 3: Bulk Administrative Actions
**User**: Admin
**Goal**: Reload all jobs or restart safe.
**Flow**:
1. User: "Recarregue as configurações do Jenkins do disco."
2. Hermes: Uses `jenkins_cli reload-configuration`.

## Functional Requirements

### 1. Connection and Authentication
- REST: Use `JENKINS_URL`, `JENKINS_USER`, `JENKINS_PASS` (Basic Auth, no SSL check).
- CLI: Use the `jenkins_cli` wrapper function (handles `-auth` and `-noCertificateCheck`).

### 2. Monitoring Tools (REST)
- List jobs/builds.
- Get build details/artifacts.
- Health reports.

### 3. Configuration Tools (CLI)
- **Get/Update Job XML**: Manage raw configuration.
- **Copy Job**: Clone existing jobs.
- **Delete/Disable/Enable Job**: Atomic lifecycle management.

### 4. System Tools (Combined)
- **Groovy Scripts (REST)**: Execute complex logic via `/scriptText`.
- **System Info (CLI)**: `version`, `who-am-i`, `list-plugins`.

## Success Criteria

- 100% of CLI commands defined in `ref-skills` are accessible via Hermes tools.
- Configuration XMLs can be retrieved and updated without CSRF errors.
- Hermes correctly switches between REST and CLI based on the task (Monitoring vs Admin).
- All tools handle nested paths using appropriate conventions (`/job/` for REST, simple name for CLI if supported).
