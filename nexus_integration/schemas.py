"""Tool schemas for Nexus Integration."""

NEXUS_LIST_REPOSITORIES = {
    "name": "nexus_list_repositories",
    "description": "List all repositories configured in Nexus.",
    "parameters": {
        "type": "object",
        "properties": {},
        "required": [],
    },
}

NEXUS_GET_REPOSITORY = {
    "name": "nexus_get_repository",
    "description": "Get details for a specific repository.",
    "parameters": {
        "type": "object",
        "properties": {
            "repository_name": {
                "type": "string",
                "description": "Name of the repository.",
            },
        },
        "required": ["repository_name"],
    },
}

NEXUS_LIST_COMPONENTS = {
    "name": "nexus_list_components",
    "description": "List components in a specific repository.",
    "parameters": {
        "type": "object",
        "properties": {
            "repository": {
                "type": "string",
                "description": "Repository name.",
            },
            "continuation_token": {
                "type": "string",
                "description": "Token for pagination.",
            },
        },
        "required": ["repository"],
    },
}

NEXUS_SEARCH_COMPONENTS = {
    "name": "nexus_search_components",
    "description": "Search for components using various filters.",
    "parameters": {
        "type": "object",
        "properties": {
            "repository": {"type": "string", "description": "Repository name."},
            "format": {"type": "string", "description": "Component format (maven2, npm, etc.)."},
            "group": {"type": "string", "description": "Group ID or namespace."},
            "name": {"type": "string", "description": "Component name."},
            "version": {"type": "string", "description": "Component version."},
            "md5": {"type": "string", "description": "MD5 hash."},
            "sha1": {"type": "string", "description": "SHA-1 hash."},
        },
        "required": [],
    },
}

NEXUS_SEARCH_ASSETS = {
    "name": "nexus_search_assets",
    "description": "Search for assets using various filters.",
    "parameters": {
        "type": "object",
        "properties": {
            "repository": {"type": "string", "description": "Repository name."},
            "format": {"type": "string", "description": "Asset format."},
            "group": {"type": "string", "description": "Group ID."},
            "name": {"type": "string", "description": "Name."},
            "version": {"type": "string", "description": "Version."},
        },
        "required": [],
    },
}
