# Data Model: gitlab-integration Plugin

## Entities

### Project (Repository)
Represents a GitLab project.
- **id**: Integer. Unique identifier.
- **name**: String. Project name.
- **name_with_namespace**: String. Full name including group/user.
- **path_with_namespace**: String. Full path including group/user.
- **default_branch**: String. Default branch (e.g., 'master', 'main').
- **web_url**: String. URL to view the project in a browser.

### Group
Represents a GitLab group.
- **id**: Integer. Unique identifier.
- **name**: String. Group name.
- **full_path**: String. Full path of the group.
- **web_url**: String. URL to view the group.

### Merge Request
Represents a request to merge code changes.
- **id**: Integer. Internal ID.
- **iid**: Integer. Project-specific visible ID.
- **project_id**: Integer. ID of the project it belongs to.
- **title**: String. MR title.
- **state**: String. MR state ('opened', 'closed', 'merged', 'locked').
- **source_branch**: String. Branch containing changes.
- **target_branch**: String. Branch to merge into.

### Branch
Represents a git branch in a project.
- **name**: String. Branch name.
- **merged**: Boolean. Whether it's already merged.
- **protected**: Boolean. Whether it's protected.

### File
Represents a file in a repository.
- **file_path**: String. Path to the file.
- **content**: String. Raw text content (for the raw content tool).

### User
Represents a GitLab user.
- **id**: Integer. Unique identifier.
- **username**: String. User's handle.
- **name**: String. User's display name.

## Core Operations (State Transitions)

### Merge Request Lifecycle
- **Create**: `POST /projects/:id/merge_requests`
- **Approve**: `POST /projects/:id/merge_requests/:iid/approve`
- **Merge**: `PUT /projects/:id/merge_requests/:iid/merge`
- **Close**: `PUT /projects/:id/merge_requests/:iid` (with `state_event=close`)

### Branch Management
- **Create**: `POST /projects/:id/repository/branches`
- **Delete**: `DELETE /projects/:id/repository/branches/:branch`
- **Protect**: `PUT /projects/:id/repository/branches/:branch/protect`
