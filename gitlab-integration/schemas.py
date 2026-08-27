"""Tool schemas for GitLab Integration."""

LIST_REPOSITORIES = {
    "name": "list_repositories",
    "description": "List all accessible GitLab repositories (projects).",
    "parameters": {
        "type": "object",
        "properties": {},
    },
}

LIST_REPOSITORIES_SEARCH = {
    "name": "list_repositories_search",
    "description": "Search for GitLab repositories by name, path, or description.",
    "parameters": {
        "type": "object",
        "properties": {
            "search": {
                "type": "string",
                "description": "Search term (e.g., 'hermes', 'api')",
            },
        },
        "required": ["search"],
    },
}

GET_REPOSITORY_INFO = {
    "name": "get_repository_info",
    "description": "Get detailed information about a specific GitLab repository.",
    "parameters": {
        "type": "object",
        "properties": {
            "repo_id": {
                "type": "string",
                "description": "The ID or full path of the repository",
            },
        },
        "required": ["repo_id"],
    },
}

LIST_REPOSITORY_FILES = {
    "name": "list_repository_files",
    "description": "List files and directories in a repository at a specific path.",
    "parameters": {
        "type": "object",
        "properties": {
            "repo_id": {
                "type": "string",
                "description": "The ID or full path of the repository",
            },
            "path": {
                "type": "string",
                "description": "Path to list (e.g., 'src', 'docs'). Defaults to root.",
            },
            "ref": {
                "type": "string",
                "description": "The name of a repository branch or tag or if not given the default branch.",
            },
            "recursive": {
                "type": "boolean",
                "description": "Whether to list files recursively.",
            },
        },
        "required": ["repo_id"],
    },
}

SEARCH_FILES_IN_REPOSITORY = {
    "name": "search_files_in_repository",
    "description": "Search for files by name within a repository.",
    "parameters": {
        "type": "object",
        "properties": {
            "repo_id": {
                "type": "string",
                "description": "The ID or full path of the repository",
            },
            "search": {
                "type": "string",
                "description": "Search term for filenames",
            },
        },
        "required": ["repo_id", "search"],
    },
}

GET_RAW_FILE_CONTENT = {
    "name": "get_raw_file_content",
    "description": "Get the raw text content of a file from a repository.",
    "parameters": {
        "type": "object",
        "properties": {
            "repo_id": {
                "type": "string",
                "description": "The ID or full path of the repository",
            },
            "file_path": {
                "type": "string",
                "description": "Full path to the file (e.g., 'src/main.py')",
            },
            "ref": {
                "type": "string",
                "description": "The name of a repository branch or tag. Defaults to HEAD.",
            },
        },
        "required": ["repo_id", "file_path"],
    },
}

LIST_MERGE_REQUESTS = {
    "name": "list_merge_requests",
    "description": "List merge requests for a repository.",
    "parameters": {
        "type": "object",
        "properties": {
            "repo_id": {
                "type": "string",
                "description": "The ID or full path of the repository",
            },
            "state": {
                "type": "string",
                "enum": ["opened", "closed", "merged", "locked", "all"],
                "description": "Filter by MR state. Defaults to 'opened'.",
            },
        },
        "required": ["repo_id"],
    },
}

GET_MERGE_REQUEST_INFO = {
    "name": "get_merge_request_info",
    "description": "Get detailed information about a specific merge request.",
    "parameters": {
        "type": "object",
        "properties": {
            "repo_id": {
                "type": "string",
                "description": "The ID or full path of the repository",
            },
            "mr_id": {
                "type": "integer",
                "description": "The IID (Internal ID) of the merge request",
            },
        },
        "required": ["repo_id", "mr_id"],
    },
}

GET_MERGE_REQUEST_CHANGES = {
    "name": "get_merge_request_changes",
    "description": "Get the changes (diffs) of a specific merge request.",
    "parameters": {
        "type": "object",
        "properties": {
            "repo_id": {
                "type": "string",
                "description": "The ID or full path of the repository",
            },
            "mr_id": {
                "type": "integer",
                "description": "The IID (Internal ID) of the merge request",
            },
        },
        "required": ["repo_id", "mr_id"],
    },
}

CREATE_MERGE_REQUEST = {
    "name": "create_merge_request",
    "description": "Create a new merge request.",
    "parameters": {
        "type": "object",
        "properties": {
            "repo_id": {
                "type": "string",
                "description": "The ID or full path of the repository",
            },
            "source_branch": {
                "type": "string",
                "description": "The source branch",
            },
            "target_branch": {
                "type": "string",
                "description": "The target branch",
            },
            "title": {
                "type": "string",
                "description": "The title of the merge request",
            },
            "description": {
                "type": "string",
                "description": "The description of the merge request",
            },
        },
        "required": ["repo_id", "source_branch", "target_branch", "title"],
    },
}

APPROVE_MERGE_REQUEST = {
    "name": "approve_merge_request",
    "description": "Approve a merge request.",
    "parameters": {
        "type": "object",
        "properties": {
            "repo_id": {
                "type": "string",
                "description": "The ID or full path of the repository",
            },
            "mr_id": {
                "type": "integer",
                "description": "The IID (Internal ID) of the merge request",
            },
        },
        "required": ["repo_id", "mr_id"],
    },
}

MERGE_MERGE_REQUEST = {
    "name": "merge_merge_request",
    "description": "Merge a merge request.",
    "parameters": {
        "type": "object",
        "properties": {
            "repo_id": {
                "type": "string",
                "description": "The ID or full path of the repository",
            },
            "mr_id": {
                "type": "integer",
                "description": "The IID (Internal ID) of the merge request",
            },
        },
        "required": ["repo_id", "mr_id"],
    },
}

CLOSE_MERGE_REQUEST = {
    "name": "close_merge_request",
    "description": "Close a merge request without merging.",
    "parameters": {
        "type": "object",
        "properties": {
            "repo_id": {
                "type": "string",
                "description": "The ID or full path of the repository",
            },
            "mr_id": {
                "type": "integer",
                "description": "The IID (Internal ID) of the merge request",
            },
        },
        "required": ["repo_id", "mr_id"],
    },
}

LIST_BRANCHES = {
    "name": "list_branches",
    "description": "List all branches of a repository.",
    "parameters": {
        "type": "object",
        "properties": {
            "repo_id": {
                "type": "string",
                "description": "The ID or full path of the repository",
            },
        },
        "required": ["repo_id"],
    },
}

LIST_REPOSITORY_TAGS = {
    "name": "list_repository_tags",
    "description": "List all tags of a repository.",
    "parameters": {
        "type": "object",
        "properties": {
            "repo_id": {
                "type": "string",
                "description": "The ID or full path of the repository",
            },
        },
        "required": ["repo_id"],
    },
}

GET_BRANCH_INFO = {
    "name": "get_branch_info",
    "description": "Get information about a specific branch.",
    "parameters": {
        "type": "object",
        "properties": {
            "repo_id": {
                "type": "string",
                "description": "The ID or full path of the repository",
            },
            "branch_name": {
                "type": "string",
                "description": "The name of the branch",
            },
        },
        "required": ["repo_id", "branch_name"],
    },
}

CREATE_BRANCH = {
    "name": "create_branch",
    "description": "Create a new branch in a repository.",
    "parameters": {
        "type": "object",
        "properties": {
            "repo_id": {
                "type": "string",
                "description": "The ID or full path of the repository",
            },
            "branch_name": {
                "type": "string",
                "description": "The name of the new branch",
            },
            "source_branch": {
                "type": "string",
                "description": "The name of the branch to create from",
            },
        },
        "required": ["repo_id", "branch_name", "source_branch"],
    },
}

DELETE_BRANCH = {
    "name": "delete_branch",
    "description": "Delete a branch from a repository.",
    "parameters": {
        "type": "object",
        "properties": {
            "repo_id": {
                "type": "string",
                "description": "The ID or full path of the repository",
            },
            "branch_name": {
                "type": "string",
                "description": "The name of the branch to delete",
            },
        },
        "required": ["repo_id", "branch_name"],
    },
}

PROTECT_BRANCH = {
    "name": "protect_branch",
    "description": "Protect a branch from push and force push.",
    "parameters": {
        "type": "object",
        "properties": {
            "repo_id": {
                "type": "string",
                "description": "The ID or full path of the repository",
            },
            "branch_name": {
                "type": "string",
                "description": "The name of the branch to protect",
            },
        },
        "required": ["repo_id", "branch_name"],
    },
}

LIST_GROUPS = {
    "name": "list_groups",
    "description": "List all accessible GitLab groups.",
    "parameters": {
        "type": "object",
        "properties": {},
    },
}

LIST_GROUPS_SEARCH = {
    "name": "list_groups_search",
    "description": "Search for GitLab groups by name or path.",
    "parameters": {
        "type": "object",
        "properties": {
            "search": {
                "type": "string",
                "description": "Search term",
            },
        },
        "required": ["search"],
    },
}

GET_GROUP_INFO = {
    "name": "get_group_info",
    "description": "Get detailed information about a specific group.",
    "parameters": {
        "type": "object",
        "properties": {
            "group_id": {
                "type": "string",
                "description": "The ID or full path of the group",
            },
        },
        "required": ["group_id"],
    },
}

LIST_GROUP_REPOSITORIES = {
    "name": "list_group_repositories",
    "description": "List all repositories within a specific group.",
    "parameters": {
        "type": "object",
        "properties": {
            "group_id": {
                "type": "string",
                "description": "The ID or full path of the group",
            },
        },
        "required": ["group_id"],
    },
}

LIST_GROUP_REPOSITORIES_SEARCH = {
    "name": "list_group_repositories_search",
    "description": "Search for repositories within a specific group.",
    "parameters": {
        "type": "object",
        "properties": {
            "group_id": {
                "type": "string",
                "description": "The ID or full path of the group",
            },
            "search": {
                "type": "string",
                "description": "Search term",
            },
        },
        "required": ["group_id", "search"],
    },
}

LIST_GROUP_MEMBERS = {
    "name": "list_group_members",
    "description": "List members of a GitLab group.",
    "parameters": {
        "type": "object",
        "properties": {
            "group_id": {
                "type": "string",
                "description": "The ID or full path of the group",
            },
        },
        "required": ["group_id"],
    },
}

CREATE_GROUP = {
    "name": "create_group",
    "description": "Create a new GitLab group.",
    "parameters": {
        "type": "object",
        "properties": {
            "name": {
                "type": "string",
                "description": "The name of the group",
            },
            "path": {
                "type": "string",
                "description": "The path of the group",
            },
            "description": {
                "type": "string",
                "description": "Optional group description",
            },
            "visibility": {
                "type": "string",
                "enum": ["private", "internal", "public"],
                "description": "Group visibility level",
            },
        },
        "required": ["name", "path"],
    },
}

ADD_PROJECT_TO_GROUP = {
    "name": "add_project_to_group",
    "description": "Transfer a project to a new group namespace.",
    "parameters": {
        "type": "object",
        "properties": {
            "group_id": {
                "type": "string",
                "description": "The ID or full path of the target group",
            },
            "repo_id": {
                "type": "string",
                "description": "The ID or full path of the repository to transfer",
            },
        },
        "required": ["group_id", "repo_id"],
    },
}

CHECK_USER_PERMISSIONS = {
    "name": "check_user_permissions",
    "description": "Check access level of a user in a specific project.",
    "parameters": {
        "type": "object",
        "properties": {
            "repo_id": {
                "type": "string",
                "description": "The ID or full path of the repository",
            },
            "user_id": {
                "type": "string",
                "description": "The ID of the user",
            },
        },
        "required": ["repo_id", "user_id"],
    },
}

LIST_PROJECT_MEMBERS = {
    "name": "list_project_members",
    "description": "List members of a specific GitLab project.",
    "parameters": {
        "type": "object",
        "properties": {
            "repo_id": {
                "type": "string",
                "description": "The ID or full path of the repository",
            },
        },
        "required": ["repo_id"],
    },
}

GET_USER_INFO = {
    "name": "get_user_info",
    "description": "Get detailed information about a GitLab user by ID.",
    "parameters": {
        "type": "object",
        "properties": {
            "user_id": {
                "type": "string",
                "description": "The ID of the user",
            },
        },
        "required": ["user_id"],
    },
}

ADD_USER_TO_PROJECT = {
    "name": "add_user_to_project",
    "description": "Add a user to a project with a specific access level.",
    "parameters": {
        "type": "object",
        "properties": {
            "repo_id": {
                "type": "string",
                "description": "The ID or full path of the repository",
            },
            "user_id": {
                "type": "string",
                "description": "The ID of the user",
            },
            "access_level": {
                "type": "integer",
                "description": "Access level (e.g., 10=Guest, 20=Reporter, 30=Developer, 40=Maintainer, 50=Owner)",
            },
        },
        "required": ["repo_id", "user_id", "access_level"],
    },
}

REMOVE_USER_FROM_PROJECT = {
    "name": "remove_user_from_project",
    "description": "Remove a user from a project.",
    "parameters": {
        "type": "object",
        "properties": {
            "repo_id": {
                "type": "string",
                "description": "The ID or full path of the repository",
            },
            "user_id": {
                "type": "string",
                "description": "The ID of the user",
            },
        },
        "required": ["repo_id", "user_id"],
    },
}

CHANGE_USER_PERMISSIONS = {
    "name": "change_user_permissions",
    "description": "Change the access level of a user in a project.",
    "parameters": {
        "type": "object",
        "properties": {
            "repo_id": {
                "type": "string",
                "description": "The ID or full path of the repository",
            },
            "user_id": {
                "type": "string",
                "description": "The ID of the user",
            },
            "access_level": {
                "type": "integer",
                "description": "New access level",
            },
        },
        "required": ["repo_id", "user_id", "access_level"],
    },
}
