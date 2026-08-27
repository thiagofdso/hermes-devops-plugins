"""Tool handlers for GitLab Integration."""

import json
import logging
from urllib.parse import quote
from .client import GitLabClient

logger = logging.getLogger(__name__)

# Initialize the shared GitLab client
client = GitLabClient()

# --- Helper Functions for Data Filtering and Encoding ---

def _encode_id(identifier):
    """Encodes project/group path for use in URL."""
    if isinstance(identifier, str) and "/" in identifier:
        return quote(identifier, safe='')
    return identifier

def _filter_project_data(project_data: dict) -> dict:
    """Filters project data to essential fields."""
    if not project_data:
        return {}
    
    namespace = project_data.get('namespace', {}) or {}
    
    return {
        "id": project_data.get('id'),
        "name": project_data.get('name'),
        "name_with_namespace": project_data.get('name_with_namespace'),
        "path_with_namespace": project_data.get('path_with_namespace'),
        "default_branch": project_data.get('default_branch'),
        "web_url": project_data.get('web_url'),
        "namespace_id": namespace.get('id'),
        "namespace_name": namespace.get('name'),
        "namespace_path": namespace.get('path')
    }

def _filter_group_data(group_data: dict) -> dict:
    """Filters group data to essential fields."""
    if not group_data:
        return {}
    
    return {
        "id": group_data.get('id'),
        "name": group_data.get('name'),
        "full_path": group_data.get('full_path'),
        "web_url": group_data.get('web_url'),
        "description": group_data.get('description')
    }

def _get_all_pages(endpoint, params=None):
    """Utility to fetch all pages for a paginated endpoint."""
    all_results = []
    page = 1
    per_page = 100
    
    if params is None:
        params = {}
    
    while True:
        params['page'] = page
        params['per_page'] = per_page
        
        page_data = client.get(endpoint, params=params)
        
        if not page_data or not isinstance(page_data, list):
            break
            
        all_results.extend(page_data)
        
        if len(page_data) < per_page:
            break
        
        page += 1
        
    return all_results

# --- Tool Handlers ---

# US1: Project Exploration

def list_repositories(args: dict, **kwargs) -> str:
    """List all accessible GitLab repositories."""
    try:
        projects = _get_all_pages("/projects")
        filtered = [_filter_project_data(p) for p in projects]
        return json.dumps(filtered)
    except Exception as e:
        return json.dumps({"error": str(e)})

def list_repositories_search(args: dict, **kwargs) -> str:
    """Search for GitLab repositories."""
    search = args.get("search")
    try:
        projects = _get_all_pages("/projects", params={"search": search})
        filtered = [_filter_project_data(p) for p in projects]
        return json.dumps(filtered)
    except Exception as e:
        return json.dumps({"error": str(e)})

def get_repository_info(args: dict, **kwargs) -> str:
    """Get detailed information about a specific GitLab repository."""
    repo_id = args.get("repo_id")
    try:
        project = client.get(f"/projects/{_encode_id(repo_id)}")
        return json.dumps(project)
    except Exception as e:
        return json.dumps({"error": str(e)})

# US1: Group Exploration

def list_groups(args: dict, **kwargs) -> str:
    """List all accessible GitLab groups."""
    try:
        groups = _get_all_pages("/groups")
        filtered = [_filter_group_data(g) for g in groups]
        return json.dumps(filtered)
    except Exception as e:
        return json.dumps({"error": str(e)})

def list_groups_search(args: dict, **kwargs) -> str:
    """Search for GitLab groups."""
    search = args.get("search")
    try:
        groups = _get_all_pages("/groups", params={"search": search})
        filtered = [_filter_group_data(g) for g in groups]
        return json.dumps(filtered)
    except Exception as e:
        return json.dumps({"error": str(e)})

def get_group_info(args: dict, **kwargs) -> str:
    """Get detailed information about a specific group."""
    group_id = args.get("group_id")
    try:
        group = client.get(f"/groups/{_encode_id(group_id)}")
        return json.dumps(group)
    except Exception as e:
        return json.dumps({"error": str(e)})

def list_group_repositories(args: dict, **kwargs) -> str:
    """List all repositories within a specific group."""
    group_id = args.get("group_id")
    try:
        projects = _get_all_pages(f"/groups/{_encode_id(group_id)}/projects")
        filtered = [_filter_project_data(p) for p in projects]
        return json.dumps(filtered)
    except Exception as e:
        return json.dumps({"error": str(e)})

def list_group_repositories_search(args: dict, **kwargs) -> str:
    """Search for repositories within a specific group."""
    group_id = args.get("group_id")
    search = args.get("search")
    try:
        projects = _get_all_pages(f"/groups/{_encode_id(group_id)}/projects", params={"search": search})
        filtered = [_filter_project_data(p) for p in projects]
        return json.dumps(filtered)
    except Exception as e:
        return json.dumps({"error": str(e)})

# US2: Code and File Access

def list_repository_files(args: dict, **kwargs) -> str:
    """List files and directories in a repository."""
    repo_id = args.get("repo_id")
    path = args.get("path", "")
    ref = args.get("ref")
    recursive = args.get("recursive", False)
    
    params = {}
    if path: params["path"] = path
    if ref: params["ref"] = ref
    if recursive: params["recursive"] = "true"
    
    try:
        files = client.get(f"/projects/{_encode_id(repo_id)}/repository/tree", params=params)
        return json.dumps(files)
    except Exception as e:
        return json.dumps({"error": str(e)})

def search_files_in_repository(args: dict, **kwargs) -> str:
    """Search for files within a repository."""
    repo_id = args.get("repo_id")
    search = args.get("search")
    try:
        # GitLab search API for blobs/files
        results = client.get(f"/projects/{_encode_id(repo_id)}/search", params={"scope": "blobs", "search": search})
        return json.dumps(results)
    except Exception as e:
        return json.dumps({"error": str(e)})

def get_raw_file_content(args: dict, **kwargs) -> str:
    """Get the raw text content of a file."""
    repo_id = args.get("repo_id")
    file_path = args.get("file_path")
    ref = args.get("ref", "HEAD")
    
    from urllib.parse import quote
    encoded_path = quote(file_path, safe='')
    
    try:
        content = client.get_raw(f"/projects/{_encode_id(repo_id)}/repository/files/{encoded_path}/raw", params={"ref": ref})
        return content # Return raw content as string
    except Exception as e:
        return json.dumps({"error": str(e)})

# US3: Merge Requests

def list_merge_requests(args: dict, **kwargs) -> str:
    """List merge requests for a repository."""
    repo_id = args.get("repo_id")
    state = args.get("state", "opened")
    try:
        mrs = client.get(f"/projects/{_encode_id(repo_id)}/merge_requests", params={"state": state})
        return json.dumps(mrs)
    except Exception as e:
        return json.dumps({"error": str(e)})

def get_merge_request_info(args: dict, **kwargs) -> str:
    """Get detailed information about a specific merge request."""
    repo_id = args.get("repo_id")
    mr_id = args.get("mr_id")
    try:
        mr = client.get(f"/projects/{_encode_id(repo_id)}/merge_requests/{mr_id}")
        return json.dumps(mr)
    except Exception as e:
        return json.dumps({"error": str(e)})

def get_merge_request_changes(args: dict, **kwargs) -> str:
    """Get the changes (diffs) of a specific merge request."""
    repo_id = args.get("repo_id")
    mr_id = args.get("mr_id")
    try:
        changes = client.get(f"/projects/{repo_id}/merge_requests/{mr_id}/changes")
        return json.dumps(changes)
    except Exception as e:
        return json.dumps({"error": str(e)})

def create_merge_request(args: dict, **kwargs) -> str:
    """Create a new merge request."""
    repo_id = args.get("repo_id")
    data = {
        "source_branch": args.get("source_branch"),
        "target_branch": args.get("target_branch"),
        "title": args.get("title"),
        "description": args.get("description", "")
    }
    try:
        mr = client.post(f"/projects/{_encode_id(repo_id)}/merge_requests", json=data)
        return json.dumps(mr)
    except Exception as e:
        return json.dumps({"error": str(e)})

def approve_merge_request(args: dict, **kwargs) -> str:
    """Approve a merge request."""
    repo_id = args.get("repo_id")
    mr_id = args.get("mr_id")
    try:
        result = client.post(f"/projects/{repo_id}/merge_requests/{mr_id}/approve")
        return json.dumps(result)
    except Exception as e:
        return json.dumps({"error": str(e)})

def merge_merge_request(args: dict, **kwargs) -> str:
    """Merge a merge request."""
    repo_id = args.get("repo_id")
    mr_id = args.get("mr_id")
    try:
        result = client.put(f"/projects/{repo_id}/merge_requests/{mr_id}/merge")
        return json.dumps(result)
    except Exception as e:
        return json.dumps({"error": str(e)})

def close_merge_request(args: dict, **kwargs) -> str:
    """Close a merge request."""
    repo_id = args.get("repo_id")
    mr_id = args.get("mr_id")
    try:
        result = client.put(f"/projects/{_encode_id(repo_id)}/merge_requests/{mr_id}", json={"state_event": "close"})
        return json.dumps(result)
    except Exception as e:
        return json.dumps({"error": str(e)})

# US3: Branch Management

def list_branches(args: dict, **kwargs) -> str:
    """List all branches of a repository."""
    repo_id = args.get("repo_id")
    try:
        branches = client.get(f"/projects/{_encode_id(repo_id)}/repository/branches")
        return json.dumps(branches)
    except Exception as e:
        return json.dumps({"error": str(e)})

def list_repository_tags(args: dict, **kwargs) -> str:
    """List all tags of a repository."""
    repo_id = args.get("repo_id")
    try:
        tags = _get_all_pages(f"/projects/{_encode_id(repo_id)}/repository/tags")
        return json.dumps(tags)
    except Exception as e:
        return json.dumps({"error": str(e)})

def get_branch_info(args: dict, **kwargs) -> str:
    """Get information about a specific branch."""
    repo_id = args.get("repo_id")
    branch_name = args.get("branch_name")
    try:
        branch = client.get(f"/projects/{_encode_id(repo_id)}/repository/branches/{_encode_id(branch_name)}")
        return json.dumps(branch)
    except Exception as e:
        return json.dumps({"error": str(e)})

def create_branch(args: dict, **kwargs) -> str:
    """Create a new branch."""
    repo_id = args.get("repo_id")
    params = {
        "branch": args.get("branch_name"),
        "ref": args.get("source_branch")
    }
    try:
        branch = client.post(f"/projects/{_encode_id(repo_id)}/repository/branches", params=params)
        return json.dumps(branch)
    except Exception as e:
        return json.dumps({"error": str(e)})

def delete_branch(args: dict, **kwargs) -> str:
    """Delete a branch."""
    repo_id = args.get("repo_id")
    branch_name = args.get("branch_name")
    try:
        result = client.delete(f"/projects/{_encode_id(repo_id)}/repository/branches/{_encode_id(branch_name)}")
        return json.dumps(result)
    except Exception as e:
        return json.dumps({"error": str(e)})

def protect_branch(args: dict, **kwargs) -> str:
    """Protect a branch."""
    repo_id = args.get("repo_id")
    branch_name = args.get("branch_name")
    try:
        result = client.put(f"/projects/{_encode_id(repo_id)}/repository/branches/{_encode_id(branch_name)}/protect")
        return json.dumps(result)
    except Exception as e:
        return json.dumps({"error": str(e)})

# US4: Permissions and Members

def check_user_permissions(args: dict, **kwargs) -> str:
    """Check access level of a user in a project."""
    repo_id = args.get("repo_id")
    user_id = args.get("user_id")
    try:
        member = client.get(f"/projects/{_encode_id(repo_id)}/members/{user_id}")
        return json.dumps(member)
    except Exception as e:
        return json.dumps({"error": str(e)})

def list_project_members(args: dict, **kwargs) -> str:
    """List members of a project."""
    repo_id = args.get("repo_id")
    try:
        members = client.get(f"/projects/{_encode_id(repo_id)}/members")
        return json.dumps(members)
    except Exception as e:
        return json.dumps({"error": str(e)})

def list_group_members(args: dict, **kwargs) -> str:
    """List members of a group."""
    group_id = args.get("group_id")
    try:
        members = client.get(f"/groups/{_encode_id(group_id)}/members")
        return json.dumps(members)
    except Exception as e:
        return json.dumps({"error": str(e)})

def get_user_info(args: dict, **kwargs) -> str:
    """Get detailed information about a user."""
    user_id = args.get("user_id")
    try:
        user = client.get(f"/users/{user_id}")
        return json.dumps(user)
    except Exception as e:
        return json.dumps({"error": str(e)})

def add_user_to_project(args: dict, **kwargs) -> str:
    """Add a user to a project."""
    repo_id = args.get("repo_id")
    data = {
        "user_id": args.get("user_id"),
        "access_level": args.get("access_level")
    }
    try:
        result = client.post(f"/projects/{_encode_id(repo_id)}/members", json=data)
        return json.dumps(result)
    except Exception as e:
        return json.dumps({"error": str(e)})

def remove_user_from_project(args: dict, **kwargs) -> str:
    """Remove a user from a project."""
    repo_id = args.get("repo_id")
    user_id = args.get("user_id")
    try:
        result = client.delete(f"/projects/{_encode_id(repo_id)}/members/{user_id}")
        return json.dumps(result)
    except Exception as e:
        return json.dumps({"error": str(e)})

def change_user_permissions(args: dict, **kwargs) -> str:
    """Change user access level in a project."""
    repo_id = args.get("repo_id")
    user_id = args.get("user_id")
    data = {"access_level": args.get("access_level")}
    try:
        result = client.put(f"/projects/{_encode_id(repo_id)}/members/{user_id}", json=data)
        return json.dumps(result)
    except Exception as e:
        return json.dumps({"error": str(e)})

def create_group(args: dict, **kwargs) -> str:
    """Create a new GitLab group."""
    data = {
        "name": args.get("name"),
        "path": args.get("path"),
        "description": args.get("description", ""),
        "visibility": args.get("visibility", "private")
    }
    try:
        group = client.post("/groups", json=data)
        return json.dumps(_filter_group_data(group))
    except Exception as e:
        return json.dumps({"error": str(e)})

def add_project_to_group(args: dict, **kwargs) -> str:
    """Transfer project to a group."""
    group_id = args.get("group_id")
    repo_id = args.get("repo_id")
    try:
        result = client.put(f"/projects/{_encode_id(repo_id)}", json={"namespace": group_id})
        return json.dumps(result)
    except Exception as e:
        return json.dumps({"error": str(e)})
