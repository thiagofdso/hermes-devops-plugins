# Tool Contracts: gitlab-integration

This document defines the interface contracts for the tools provided by the `gitlab-integration` plugin.

## Repository Tools

### list_repositories
- **Arguments**: None
- **Returns**: JSON list of projects with `id`, `name`, `name_with_namespace`, `path_with_namespace`, `default_branch`, `web_url`.

### list_repositories_search
- **Arguments**: `search` (string)
- **Returns**: JSON list of matching projects.

### get_raw_file_content
- **Arguments**: `repo_id` (string/int), `file_path` (string), `ref` (string, optional)
- **Returns**: Raw text content of the file.

## Merge Request Tools

### create_merge_request
- **Arguments**: `repo_id`, `source_branch`, `target_branch`, `title`, `description` (optional)
- **Returns**: JSON object of the created MR.

### approve_merge_request
- **Arguments**: `repo_id`, `mr_id` (iid)
- **Returns**: JSON confirmation.

## Branch Tools

### create_branch
- **Arguments**: `repo_id`, `branch_name`, `source_branch`
- **Returns**: JSON object of the created branch.
