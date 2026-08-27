"""GitLab Integration plugin for Hermes Agent."""

import logging
from pathlib import Path
from . import schemas, tools

logger = logging.getLogger(__name__)

def register(ctx):
    """Register GitLab tools and skills."""
    
    # US1: Exploration
    ctx.register_tool(name="list_repositories", toolset="gitlab", 
                      schema=schemas.LIST_REPOSITORIES, handler=tools.list_repositories)
    ctx.register_tool(name="list_repositories_search", toolset="gitlab", 
                      schema=schemas.LIST_REPOSITORIES_SEARCH, handler=tools.list_repositories_search)
    ctx.register_tool(name="get_repository_info", toolset="gitlab", 
                      schema=schemas.GET_REPOSITORY_INFO, handler=tools.get_repository_info)
    ctx.register_tool(name="list_groups", toolset="gitlab", 
                      schema=schemas.LIST_GROUPS, handler=tools.list_groups)
    ctx.register_tool(name="list_groups_search", toolset="gitlab", 
                      schema=schemas.LIST_GROUPS_SEARCH, handler=tools.list_groups_search)
    ctx.register_tool(name="get_group_info", toolset="gitlab", 
                      schema=schemas.GET_GROUP_INFO, handler=tools.get_group_info)
    ctx.register_tool(name="list_group_repositories", toolset="gitlab", 
                      schema=schemas.LIST_GROUP_REPOSITORIES, handler=tools.list_group_repositories)
    ctx.register_tool(name="list_group_repositories_search", toolset="gitlab", 
                      schema=schemas.LIST_GROUP_REPOSITORIES_SEARCH, handler=tools.list_group_repositories_search)

    # US2: File Access
    ctx.register_tool(name="list_repository_files", toolset="gitlab", 
                      schema=schemas.LIST_REPOSITORY_FILES, handler=tools.list_repository_files)
    ctx.register_tool(name="search_files_in_repository", toolset="gitlab", 
                      schema=schemas.SEARCH_FILES_IN_REPOSITORY, handler=tools.search_files_in_repository)
    ctx.register_tool(name="get_raw_file_content", toolset="gitlab", 
                      schema=schemas.GET_RAW_FILE_CONTENT, handler=tools.get_raw_file_content)

    # US3: Merge Requests
    ctx.register_tool(name="list_merge_requests", toolset="gitlab", 
                      schema=schemas.LIST_MERGE_REQUESTS, handler=tools.list_merge_requests)
    ctx.register_tool(name="get_merge_request_info", toolset="gitlab", 
                      schema=schemas.GET_MERGE_REQUEST_INFO, handler=tools.get_merge_request_info)
    ctx.register_tool(name="get_merge_request_changes", toolset="gitlab", 
                      schema=schemas.GET_MERGE_REQUEST_CHANGES, handler=tools.get_merge_request_changes)
    ctx.register_tool(name="create_merge_request", toolset="gitlab", 
                      schema=schemas.CREATE_MERGE_REQUEST, handler=tools.create_merge_request)
    ctx.register_tool(name="approve_merge_request", toolset="gitlab", 
                      schema=schemas.APPROVE_MERGE_REQUEST, handler=tools.approve_merge_request)
    ctx.register_tool(name="merge_merge_request", toolset="gitlab", 
                      schema=schemas.MERGE_MERGE_REQUEST, handler=tools.merge_merge_request)
    ctx.register_tool(name="close_merge_request", toolset="gitlab", 
                      schema=schemas.CLOSE_MERGE_REQUEST, handler=tools.close_merge_request)

    # US3: Branches
    ctx.register_tool(name="list_branches", toolset="gitlab", 
                      schema=schemas.LIST_BRANCHES, handler=tools.list_branches)
    ctx.register_tool(name="list_repository_tags", toolset="gitlab", 
                      schema=schemas.LIST_REPOSITORY_TAGS, handler=tools.list_repository_tags)
    ctx.register_tool(name="get_branch_info", toolset="gitlab", 
                      schema=schemas.GET_BRANCH_INFO, handler=tools.get_branch_info)
    ctx.register_tool(name="create_branch", toolset="gitlab", 
                      schema=schemas.CREATE_BRANCH, handler=tools.create_branch)
    ctx.register_tool(name="delete_branch", toolset="gitlab", 
                      schema=schemas.DELETE_BRANCH, handler=tools.delete_branch)
    ctx.register_tool(name="protect_branch", toolset="gitlab", 
                      schema=schemas.PROTECT_BRANCH, handler=tools.protect_branch)

    # US4: Permissions
    ctx.register_tool(name="check_user_permissions", toolset="gitlab", 
                      schema=schemas.CHECK_USER_PERMISSIONS, handler=tools.check_user_permissions)
    ctx.register_tool(name="list_project_members", toolset="gitlab", 
                      schema=schemas.LIST_PROJECT_MEMBERS, handler=tools.list_project_members)
    ctx.register_tool(name="list_group_members", toolset="gitlab", 
                      schema=schemas.LIST_GROUP_MEMBERS, handler=tools.list_group_members)
    ctx.register_tool(name="get_user_info", toolset="gitlab", 
                      schema=schemas.GET_USER_INFO, handler=tools.get_user_info)
    ctx.register_tool(name="add_user_to_project", toolset="gitlab", 
                      schema=schemas.ADD_USER_TO_PROJECT, handler=tools.add_user_to_project)
    ctx.register_tool(name="remove_user_from_project", toolset="gitlab", 
                      schema=schemas.REMOVE_USER_FROM_PROJECT, handler=tools.remove_user_from_project)
    ctx.register_tool(name="change_user_permissions", toolset="gitlab", 
                      schema=schemas.CHANGE_USER_PERMISSIONS, handler=tools.change_user_permissions)
    
    # Extra Group tools
    ctx.register_tool(name="create_group", toolset="gitlab", 
                      schema=schemas.CREATE_GROUP, handler=tools.create_group)
    ctx.register_tool(name="add_project_to_group", toolset="gitlab", 
                      schema=schemas.ADD_PROJECT_TO_GROUP, handler=tools.add_project_to_group)

    # Register bundled skills
    skills_dir = Path(__file__).parent / "skills"
    if skills_dir.exists():
        for child in sorted(skills_dir.iterdir()):
            skill_md = child / "SKILL.md"
            if child.is_dir() and skill_md.exists():
                ctx.register_skill(child.name, skill_md)

    logger.info("GitLab Integration plugin registered with %d tools and skills", 33)
