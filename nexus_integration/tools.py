import json
import logging
from typing import Any
from .client import NexusClient

logger = logging.getLogger(__name__)

def nexus_list_repositories(*args, **kwargs) -> str:
    """
    List all repositories configured in Nexus.
    """
    try:
        client = NexusClient()
        repos = client.list_repositories()
        return json.dumps(repos, indent=2)
    except Exception as e:
        logger.error(f"Error listing repositories: {e}")
        return json.dumps({"error": str(e)})

def nexus_get_repository(repository_name: str, **kwargs) -> str:
    """
    Get details for a specific repository.
    """
    try:
        client = NexusClient()
        repo = client.get_repository(repository_name)
        return json.dumps(repo, indent=2)
    except Exception as e:
        logger.error(f"Error getting repository: {e}")
        return json.dumps({"error": str(e)})

def nexus_list_components(repository: str, continuation_token: str = None, **kwargs) -> str:
    """
    List components in a specific repository.
    """
    try:
        client = NexusClient()
        result = client.list_components(repository, continuation_token)
        return json.dumps(result, indent=2)
    except Exception as e:
        logger.error(f"Error listing components: {e}")
        return json.dumps({"error": str(e)})

def nexus_search_components(**kwargs) -> str:
    """
    Search for components in Nexus.
    """
    try:
        client = NexusClient()
        # Accept kwargs like repository, group, name, version, format, md5, sha1
        result = client.search_components(**kwargs)
        
        # Filter essential fields
        components = result.get("items", [])
        filtered = []
        for comp in components:
            filtered.append({
                "id": comp.get("id"),
                "repository": comp.get("repository"),
                "format": comp.get("format"),
                "group": comp.get("group"),
                "name": comp.get("name"),
                "version": comp.get("version"),
                "assets": [{"path": a.get("path"), "downloadUrl": a.get("downloadUrl")} for a in comp.get("assets", [])]
            })
        return json.dumps(filtered, indent=2)
    except Exception as e:
        logger.error(f"Error searching components: {e}")
        return json.dumps({"error": str(e)})

def nexus_search_assets(**kwargs) -> str:
    """
    Search for assets in Nexus.
    """
    try:
        client = NexusClient()
        result = client.search_assets(**kwargs)
        
        assets = result.get("items", [])
        filtered = []
        for asset in assets:
            filtered.append({
                "id": asset.get("id"),
                "repository": asset.get("repository"),
                "format": asset.get("format"),
                "path": asset.get("path"),
                "downloadUrl": asset.get("downloadUrl"),
                "checksum": asset.get("checksum"),
                "fileSize": asset.get("fileSize")
            })
        return json.dumps(filtered, indent=2)
    except Exception as e:
        logger.error(f"Error searching assets: {e}")
        return json.dumps({"error": str(e)})
