# Research: gitlab-integration Plugin

## Summary
Porting a comprehensive set of GitLab interaction tools from a LangChain project to a Hermes Agent plugin. The plugin will provide tools for repository management, Merge Request lifecycle, branch management, group exploration, and permission checks.

## Decision: Tool Architecture
Rationale: Follow the Hermes plugin pattern (Model-Schema-Handler-Registration) for consistency and ease of maintenance.
Alternatives considered:
- Direct implementation in `tools.py` (rejected: becomes too large and hard to test).
- Using an existing GitLab library like `python-gitlab` (rejected: user requested porting from `langchain-gitlab` which uses direct REST calls, and minimizing external dependencies is preferred for small plugins unless complexity warrants it).

## Tool Mapping & Porting Status

| Tool Group | Tool Name | Status | REST Endpoint (v4) |
|------------|-----------|--------|--------------------|
| Repository | list_repositories | Pending | /projects |
| Repository | list_repositories_search | Pending | /projects?search={term} |
| Repository | get_repository_info | Pending | /projects/{id} |
| Repository | list_repository_files | Pending | /projects/{id}/repository/tree |
| Repository | search_files_in_repository | Pending | /projects/{id}/search |
| Repository | get_raw_file_content | Pending | /projects/{id}/repository/files/{path}/raw |
| Merge Request | list_merge_requests | Pending | /projects/{id}/merge_requests |
| Merge Request | get_merge_request_info | Pending | /projects/{id}/merge_requests/{mr_id} |
| Merge Request | get_merge_request_changes | Pending | /projects/{id}/merge_requests/{mr_id}/changes |
| Merge Request | create_merge_request | Pending | /projects/{id}/merge_requests |
| Merge Request | approve_merge_request | Pending | /projects/{id}/merge_requests/{mr_id}/approve |
| Merge Request | merge_merge_request | Pending | /projects/{id}/merge_requests/{mr_id}/merge |
| Merge Request | close_merge_request | Pending | /projects/{id}/merge_requests/{mr_id} |
| Branch | list_branches | Pending | /projects/{id}/repository/branches |
| Branch | get_branch_info | Pending | /projects/{id}/repository/branches/{name} |
| Branch | create_branch | Pending | /projects/{id}/repository/branches |
| Branch | delete_branch | Pending | /projects/{id}/repository/branches/{name} |
| Branch | protect_branch | Pending | /projects/{id}/repository/branches/{name}/protect |
| Group | list_groups | Pending | /groups |
| Group | list_groups_search | Pending | /groups?search={term} |
| Group | get_group_info | Pending | /groups/{id} |
| Group | list_group_repositories | Pending | /groups/{id}/projects |
| Group | list_group_repositories_search | Pending | /groups/{id}/projects?search={term} |
| Group | list_group_members | Pending | /groups/{id}/members |
| Group | create_group | Pending | /groups |
| Group | add_project_to_group | Pending | /projects/{id} (update namespace) |
| Permission | check_user_permissions | Pending | /projects/{id}/members/{user_id} |
| Permission | list_project_members | Pending | /projects/{id}/members |
| Permission | get_user_info | Pending | /users/{user_id} |
| Permission | add_user_to_project | Pending | /projects/{id}/members |
| Permission | remove_user_from_project | Pending | /projects/{id}/members/{user_id} |
| Permission | change_user_permissions | Pending | /projects/{id}/members/{user_id} |

## Dependencies & Environment
- **Runtime**: Python 3.11+
- **HTTP Client**: `requests`
- **Auth**: Private Token (via `GITLAB_TOKEN`)
- **Config**: `GITLAB_URL` (Mandatory), `VERIFY_SSL` (Optional), `REQUEST_TIMEOUT` (Optional)

## Best Practices Findings
- **Pagination**: The `langchain-gitlab` implementation already handles pagination for groups and projects. This should be preserved to avoid truncated results for large GitLab instances.
- **Filtering**: Filtering results (as seen in `_filter_project_data` and `_filter_group_data`) is crucial to keep the LLM context window clean and avoid noise.
- **URL Encoding**: File paths in GitLab API must be URL-encoded (especially for the raw content endpoint).
