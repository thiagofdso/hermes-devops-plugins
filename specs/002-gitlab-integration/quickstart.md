# Quickstart: gitlab-integration Plugin

## Installation

1. Copy the `gitlab-integration` directory to `~/.hermes/plugins/`.
2. Enable the plugin in `~/.hermes/config.yaml`:
   ```yaml
   plugins:
     enabled:
       - gitlab-integration
   ```

## Configuration

Set the following environment variables:
- `GITLAB_URL`: Your GitLab instance URL (e.g., `https://gitlab.com`).
- `GITLAB_TOKEN`: Your GitLab Private Token.
- `VERIFY_SSL`: (Optional) `True` or `False`. Default is `True`.

## Common Tasks

### Searching for a Project
"Find the project named 'hermes-core'"
-> Calls `list_repositories_search(search="hermes-core")`

### Reading a File
"What is the content of the README.md in project 123?"
-> Calls `get_raw_file_content(repo_id="123", file_path="README.md")`

### Creating a Merge Request
"Create an MR to merge 'feature-branch' into 'master' in project 456 with title 'New Feature'"
-> Calls `create_merge_request(repo_id="456", source_branch="feature-branch", target_branch="master", title="New Feature")`
