"""Tool schemas for SonarQube Integration."""

SEARCH_PROJECTS = {
    "name": "search_projects",
    "description": "Searches for projects in SonarQube.",
    "parameters": {
        "type": "object",
        "properties": {
            "query": {
                "type": "string",
                "description": "Optional search string to filter projects.",
            },
        },
    },
}

GET_PROJECT_METRICS = {
    "name": "get_project_metrics",
    "description": "Retrieves code coverage and other quality metrics for a project.",
    "parameters": {
        "type": "object",
        "properties": {
            "project_key": {
                "type": "string",
                "description": "The unique key of the SonarQube project.",
            },
        },
        "required": ["project_key"],
    },
}

GET_QUALITY_GATE_STATUS = {
    "name": "get_quality_gate_status",
    "description": "Checks the quality gate status of a project.",
    "parameters": {
        "type": "object",
        "properties": {
            "project_key": {
                "type": "string",
                "description": "The unique key of the SonarQube project.",
            },
        },
        "required": ["project_key"],
    },
}

SEARCH_ISSUES = {
    "name": "search_issues",
    "description": "Retrieves code smells, vulnerabilities, and bugs for a project.",
    "parameters": {
        "type": "object",
        "properties": {
            "project_key": {
                "type": "string",
                "description": "The unique key of the SonarQube project.",
            },
            "issue_types": {
                "type": "string",
                "description": "Comma-separated list of issue types (e.g., BUG, VULNERABILITY, CODE_SMELL).",
            },
            "statuses": {
                "type": "string",
                "description": "Comma-separated list of statuses (e.g., OPEN, CONFIRMED, REOPENED).",
            },
            "page": {
                "type": "integer",
                "description": "Page number (1-based, default 1).",
            },
            "page_size": {
                "type": "integer",
                "description": "Number of issues per page (default 50).",
            },
        },
        "required": ["project_key"],
    },
}

GET_COVERAGE_BY_FILE = {
    "name": "get_coverage_by_file",
    "description": "Retrieves code coverage for each file in a project.",
    "parameters": {
        "type": "object",
        "properties": {
            "project_key": {
                "type": "string",
                "description": "The unique key of the SonarQube project.",
            },
            "page": {
                "type": "integer",
                "description": "Page number (1-based, default 1).",
            },
            "page_size": {
                "type": "integer",
                "description": "Number of files per page (default 50, max 500).",
            },
        },
        "required": ["project_key"],
    },
}

GET_ISSUE_COUNT = {
    "name": "get_issue_count",
    "description": "Retrieves the total count of issues for a project, with optional filters.",
    "parameters": {
        "type": "object",
        "properties": {
            "project_key": {
                "type": "string",
                "description": "The unique key of the SonarQube project.",
            },
            "issue_types": {
                "type": "string",
                "description": "Comma-separated list of issue types (e.g., BUG, VULNERABILITY, CODE_SMELL).",
            },
            "statuses": {
                "type": "string",
                "description": "Comma-separated list of statuses (e.g., OPEN, CONFIRMED, REOPENED).",
            },
        },
        "required": ["project_key"],
    },
}
