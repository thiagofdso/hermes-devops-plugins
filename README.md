# Hermes Plugins

This repository contains Hermes plugins for Jenkins, GitLab, SonarQube, and Sonatype Nexus Repository Manager. The tool documentation below is based on each plugin's `plugin.yaml`, `__init__.py`, and `schemas.py` files.

## Plugin Overview

| Plugin | Toolset | Purpose | Required environment |
| --- | --- | --- | --- |
| `jenkins-integration` | `jenkins` | Unified Jenkins plugin for REST and CLI operations. | `JENKINS_URL`, `JENKINS_USER`, `JENKINS_PASS` |
| `gitlab-integration` | `gitlab` | Manage GitLab repositories, files, merge requests, branches, groups, and project permissions. | `GITLAB_URL`, `GITLAB_TOKEN` |
| `sonarqube-integration` | `sonarqube` | Retrieve SonarQube projects, quality metrics, quality gate status, coverage, and issues. | `SONARQUBE_URL`, `SONARQUBE_TOKEN` |
| `nexus-integration` | `nexus` | Query Sonatype Nexus Repository Manager repositories, components, and assets. | `NEXUS_URL`, `NEXUS_USER`, `NEXUS_PASSWORD` |

Optional GitLab environment variables:

| Variable | Default | Description |
| --- | --- | --- |
| `VERIFY_SSL` | `True` | Whether SSL certificates should be verified. |
| `REQUEST_TIMEOUT` | `120` | HTTP request timeout in seconds. |

## Jenkins Tools

The Jenkins plugin registers 17 tools under the `jenkins` toolset. Some tools call Jenkins CLI commands, while others use REST endpoints or Groovy scripts through `/scriptText`.

| Tool | Purpose | Required arguments | Optional arguments |
| --- | --- | --- | --- |
| `jenkins_list_jobs` | Lists jobs at the Jenkins root or inside a specific folder. | None | `folder` string: folder path to list. |
| `jenkins_get_job_xml` | Gets the raw XML configuration of a Jenkins job via CLI. | `job_name` string: full job name. | None |
| `jenkins_update_job` | Updates an existing job XML configuration via CLI. | `job_name` string; `xml_content` string. | None |
| `jenkins_copy_job` | Copies an existing job to a new name via CLI. | `source_name` string; `dest_name` string. | None |
| `jenkins_build_job` | Triggers a Jenkins job build via CLI. | `job_name` string. | `parameters` object: build parameters as key-value pairs. |
| `jenkins_node_lifecycle` | Manages an agent node lifecycle through CLI actions. | `node_name` string; `action` string, one of `connect`, `disconnect`, `online`, `offline`. | `message` string: reason or status message. |
| `jenkins_list_plugins` | Lists installed Jenkins plugins and versions via CLI. | None | None |
| `jenkins_view_management` | Lists or deletes Jenkins views via CLI. | `action` string, one of `list`, `delete`. | `view_name` string: required by behavior when `action` is `delete`. |
| `jenkins_run_script` | Executes an arbitrary Groovy script in Jenkins through REST. | `script` string: Groovy script to run. | None |
| `jenkins_stop_build` | Stops or aborts a running build using a Groovy script. | `job_path` string; `build_number` integer. | None |
| `jenkins_list_jobs_recursive` | Recursively lists jobs and statuses starting from a root folder. | None | `folder_raiz` string, default `""`: starting folder. |
| `jenkins_bulk_update_status` | Enables or disables all Multibranch Pipelines recursively under a folder. | `folder_raiz` string; `status` string, one of `enabled`, `disabled`. | None |
| `jenkins_bulk_update_credentials` | Updates the credential ID in Organization Folders and Multibranch Pipelines recursively. | `folder_raiz` string; `novo_credential_id` string. | None |
| `jenkins_audit_agents` | Audits Jenkins VM and container agents using Groovy scripts, listing labels and launcher types. | None | `agent_type` string, one of `vm`, `container`, `all`; default `all`. |
| `jenkins_bulk_stop_queue` | Cancels all items waiting in the Jenkins queue. | None | None |
| `jenkins_get_build_log` | Gets the console log for a specific build through REST. | `job_path` string; `build_number` string: build number or `lastBuild`. | None |
| `jenkins_list_shared_libraries` | Lists configured Jenkins Global Shared Libraries using a Groovy script. | None | None |

Note: the tool is registered as `jenkins_view_management`, while its internal schema constant is named `JENKINS_VIEW_OPS`.

## GitLab Tools

The GitLab plugin registers 33 tools under the `gitlab` toolset. Repository and group identifiers accept either numeric IDs or full paths where supported by the handler.

### Repository Discovery

| Tool | Purpose | Required arguments | Optional arguments |
| --- | --- | --- | --- |
| `list_repositories` | Lists all accessible GitLab repositories/projects. | None | None |
| `list_repositories_search` | Searches repositories by name, path, or description. | `search` string. | None |
| `get_repository_info` | Gets detailed information about one repository. | `repo_id` string: repository ID or full path. | None |

### Repository Files

| Tool | Purpose | Required arguments | Optional arguments |
| --- | --- | --- | --- |
| `list_repository_files` | Lists files and directories at a repository path. | `repo_id` string. | `path` string: path to list, defaults to root; `ref` string: branch or tag, defaults to the repository default branch; `recursive` boolean. |
| `search_files_in_repository` | Searches for files by name within a repository. | `repo_id` string; `search` string. | None |
| `get_raw_file_content` | Gets raw text content for a file in a repository. | `repo_id` string; `file_path` string. | `ref` string: branch or tag, defaults to `HEAD`. |

### Merge Requests

| Tool | Purpose | Required arguments | Optional arguments |
| --- | --- | --- | --- |
| `list_merge_requests` | Lists merge requests for a repository. | `repo_id` string. | `state` string, one of `opened`, `closed`, `merged`, `locked`, `all`; defaults to `opened`. |
| `get_merge_request_info` | Gets detailed information for a merge request. | `repo_id` string; `mr_id` integer: merge request IID. | None |
| `get_merge_request_changes` | Gets changes and diffs for a merge request. | `repo_id` string; `mr_id` integer: merge request IID. | None |
| `create_merge_request` | Creates a merge request. | `repo_id` string; `source_branch` string; `target_branch` string; `title` string. | `description` string. |
| `approve_merge_request` | Approves a merge request. | `repo_id` string; `mr_id` integer: merge request IID. | None |
| `merge_merge_request` | Merges a merge request. | `repo_id` string; `mr_id` integer: merge request IID. | None |
| `close_merge_request` | Closes a merge request without merging. | `repo_id` string; `mr_id` integer: merge request IID. | None |

### Branches And Tags

| Tool | Purpose | Required arguments | Optional arguments |
| --- | --- | --- | --- |
| `list_branches` | Lists all branches in a repository. | `repo_id` string. | None |
| `list_repository_tags` | Lists all tags in a repository. | `repo_id` string. | None |
| `get_branch_info` | Gets information about a specific branch. | `repo_id` string; `branch_name` string. | None |
| `create_branch` | Creates a new branch from an existing branch or ref. | `repo_id` string; `branch_name` string; `source_branch` string. | None |
| `delete_branch` | Deletes a branch from a repository. | `repo_id` string; `branch_name` string. | None |
| `protect_branch` | Protects a branch from push and force-push operations. | `repo_id` string; `branch_name` string. | None |

### Groups

| Tool | Purpose | Required arguments | Optional arguments |
| --- | --- | --- | --- |
| `list_groups` | Lists all accessible GitLab groups. | None | None |
| `list_groups_search` | Searches groups by name or path. | `search` string. | None |
| `get_group_info` | Gets detailed information about a group. | `group_id` string: group ID or full path. | None |
| `list_group_repositories` | Lists repositories within a group. | `group_id` string. | None |
| `list_group_repositories_search` | Searches repositories within a group. | `group_id` string; `search` string. | None |
| `list_group_members` | Lists members of a GitLab group. | `group_id` string. | None |
| `create_group` | Creates a GitLab group. | `name` string; `path` string. | `description` string; `visibility` string, one of `private`, `internal`, `public`; handler default is `private`. |
| `add_project_to_group` | Transfers a project to a target group namespace. | `group_id` string; `repo_id` string. | None |

### Users And Project Permissions

| Tool | Purpose | Required arguments | Optional arguments |
| --- | --- | --- | --- |
| `check_user_permissions` | Checks a user's access level in a project. | `repo_id` string; `user_id` string. | None |
| `list_project_members` | Lists members of a GitLab project. | `repo_id` string. | None |
| `get_user_info` | Gets detailed information about a GitLab user. | `user_id` string. | None |
| `add_user_to_project` | Adds a user to a project with an access level. | `repo_id` string; `user_id` string; `access_level` integer. | None |
| `remove_user_from_project` | Removes a user from a project. | `repo_id` string; `user_id` string. | None |
| `change_user_permissions` | Changes a user's project access level. | `repo_id` string; `user_id` string; `access_level` integer. | None |

GitLab access levels follow GitLab's numeric convention as documented in the schema examples: `10` Guest, `20` Reporter, `30` Developer, `40` Maintainer, and `50` Owner.

## GitLab MR To Hermes Kanban Webhook

The `gitlab-kanban-webhook` directory contains a FastAPI service that receives GitLab Merge Request webhook events and creates review tasks in Hermes Kanban. This integration is not registered as a Hermes tool; it is a separate HTTP service that calls the Hermes CLI.

### Runtime Flow

1. GitLab sends a Merge Request event to `POST /webhook/gitlab`.
2. The service validates the `X-Gitlab-Token` header against `GITLAB_SECRET_TOKEN`.
3. Non-Merge Request payloads are ignored.
4. Merge Request actions are filtered through `GITLAB_MR_ACTIONS`, which defaults to `open,update,reopen`.
5. The service builds a Kanban task title and body from the MR payload.
6. The task is created by running `hermes kanban --board <board> create ... --json`.
7. The HTTP response returns the Kanban task ID, target assignee, board, safe command summary, and raw Kanban output.

### HTTP Endpoints

| Endpoint | Method | Purpose |
| --- | --- | --- |
| `/health` | `GET` | Returns service status, assignee, board, allowed MR actions, and idempotency mode. |
| `/webhook/gitlab` | `POST` | Receives GitLab Merge Request webhook events and creates Hermes Kanban tasks. |

### Webhook Configuration

Configure the webhook in GitLab under `Project > Settings > Webhooks`:

| Setting | Value |
| --- | --- |
| URL | `http://<host>:8788/webhook/gitlab`, or the public HTTPS reverse proxy/tunnel URL. |
| Secret token | Same value configured in `GITLAB_SECRET_TOKEN`. |
| Trigger | Merge request events. |
| SSL verification | Enable or disable according to the exposed URL and proxy setup. |

### Environment Variables

| Variable | Default | Description |
| --- | --- | --- |
| `GITLAB_SECRET_TOKEN` | None | Required shared secret used to validate the `X-Gitlab-Token` header. |
| `HERMES_BIN` | `hermes` | Hermes executable used by the webhook service. |
| `KANBAN_BOARD` | `default` | Target Hermes Kanban board. |
| `KANBAN_ASSIGNEE` | `devops` | Assignee for generated Kanban review tasks. |
| `KANBAN_TENANT` | None | Optional tenant passed to `hermes kanban create`. |
| `KANBAN_WORKSPACE` | `scratch` | Workspace assigned to created tasks. |
| `KANBAN_PRIORITY` | `0` | Priority assigned to created tasks. |
| `KANBAN_MAX_RUNTIME` | `45m` | Maximum runtime assigned to the Kanban task. |
| `KANBAN_CREATED_BY` | `gitlab-webhook` | Creator metadata for generated tasks. |
| `KANBAN_SKILLS` | `requesting-code-review` | Comma-separated skills attached to generated tasks. |
| `GITLAB_API_BASE_URL` | `https://gitlab.com/api/v4` | GitLab API base URL included for GitLab API context. |
| `GITLAB_MR_ACTIONS` | `open,update,reopen` | Comma-separated MR actions that should create Kanban tasks. |
| `IDEMPOTENCY_MODE` | `delivery` | Idempotency strategy. Use `delivery` for one task per GitLab delivery/event, or `mr` for one active task per MR. |
| `HOST` | `0.0.0.0` when running `app.py` directly | Host used when starting the app directly. The systemd unit reads it from `.env`. |
| `PORT` | `8787` when running `app.py` directly | Port used when starting the app directly. The bundled README examples use `8788` from `.env`. |

### Created Kanban Task

The generated task title follows this format:

```text
[GitLab MR] <project name> !<mr_iid>: <merge request title>
```

The task body asks the assigned DevOps reviewer to analyze infrastructure, CI/CD, security, observability, deployment, operational impact, and target-branch compatibility. It also instructs the reviewer to publish a final review comment back on the GitLab Merge Request and then complete the Kanban task with a summary and the comment URL or identifier when available.

The task body includes the MR action, project name, project ID, project URL, MR IID, MR URL, title, author, source branch, target branch, MR description, and the full raw webhook payload.

### Idempotency

The webhook passes `--idempotency-key` to `hermes kanban create`.

| Mode | Key format | Behavior |
| --- | --- | --- |
| `delivery` | `gitlab-mr-review:<project>:<mr>:<action>:<delivery>` | Creates one task per GitLab event delivery. It uses `X-Gitlab-Event-UUID` when available, otherwise falls back to commit ID, update timestamp, or action. |
| `mr` | `gitlab-mr-review:<project>:<mr>` | Creates one task per Merge Request while the existing task is not archived. |

### Local Operation

The webhook can be run manually from `gitlab-kanban-webhook` with Uvicorn after installing `requirements.txt` and loading `.env`. A user-level systemd unit is also provided in `gitlab-kanban-webhook/hermes-gitlab-kanban-webhook.service`; it runs Uvicorn from the local virtual environment and restarts on failure.

## SonarQube Tools

The SonarQube plugin registers 6 tools under the `sonarqube` toolset.

| Tool | Purpose | Required arguments | Optional arguments |
| --- | --- | --- | --- |
| `search_projects` | Searches for projects in SonarQube. | None | `query` string: optional search string used to filter projects. |
| `get_project_metrics` | Retrieves code coverage and other quality metrics for a project. | `project_key` string. | None |
| `get_quality_gate_status` | Checks the quality gate status for a project. | `project_key` string. | None |
| `search_issues` | Retrieves code smells, vulnerabilities, and bugs for a project. | `project_key` string. | `issue_types` string: comma-separated types such as `BUG,VULNERABILITY,CODE_SMELL`; `statuses` string: comma-separated statuses such as `OPEN,CONFIRMED,REOPENED`; `page` integer, default `1`; `page_size` integer, default `50`. |
| `get_coverage_by_file` | Retrieves code coverage for each file in a project. | `project_key` string. | `page` integer, default `1`; `page_size` integer, default `50`, maximum `500`. |
| `get_issue_count` | Retrieves the total issue count for a project, with optional filters. | `project_key` string. | `issue_types` string: comma-separated issue types; `statuses` string: comma-separated statuses. |

## Nexus Tools

The Nexus plugin registers 5 tools under the `nexus` toolset.

| Tool | Purpose | Required arguments | Optional arguments |
| --- | --- | --- | --- |
| `nexus_list_repositories` | Lists all repositories configured in Nexus. | None | None |
| `nexus_get_repository` | Gets details for a specific repository. | `repository_name` string. | None |
| `nexus_list_components` | Lists components in a specific repository. | `repository` string. | `continuation_token` string: pagination token. |
| `nexus_search_components` | Searches components using repository, format, group, name, version, and checksum filters. | None | `repository` string; `format` string such as `maven2` or `npm`; `group` string; `name` string; `version` string; `md5` string; `sha1` string. |
| `nexus_search_assets` | Searches assets using repository, format, group, name, and version filters. | None | `repository` string; `format` string; `group` string; `name` string; `version` string. |

## Return Values

Tool handlers generally return either raw text or JSON serialized as a string, depending on the target API and operation:

| Plugin | Typical return format |
| --- | --- |
| Jenkins | CLI output, Groovy script output, plain console logs, or REST JSON dictionaries. |
| GitLab | JSON serialized API responses, except `get_raw_file_content`, which returns raw file text. |
| SonarQube | JSON serialized SonarQube API responses. |
| Nexus | JSON serialized Nexus API responses. |

Errors are usually returned as JSON strings containing an `error` field when handlers catch exceptions.
