import os
import urllib3
import requests
from typing import Dict, Any, Optional

# Disable TLS validation warnings
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

class NexusClient:
    """Client for Sonatype Nexus Repository Manager API v1."""
    
    def __init__(self, base_url: str = None, user: str = None, password: str = None):
        self.base_url = (base_url or os.environ.get("NEXUS_URL", "")).rstrip("/")
        self.user = user or os.environ.get("NEXUS_USER")
        self.password = password or os.environ.get("NEXUS_PASSWORD")
        
        if not self.base_url:
            raise ValueError("NEXUS_URL is not configured")
            
        self.session = requests.Session()
        self.session.verify = False  # Requirements explicitly demand insecure connections
        
        if self.user and self.password:
            self.session.auth = (self.user, self.password)
            
    def _request(self, method: str, endpoint: str, **kwargs) -> Dict[str, Any]:
        """Base request method."""
        url = f"{self.base_url}/service/rest/v1/{endpoint.lstrip('/')}"
        # Explicitly force verify=False for every request
        kwargs["verify"] = False
        response = self.session.request(method, url, **kwargs)
        response.raise_for_status()
        
        # Some endpoints might return empty body or plain text
        if response.content:
            try:
                return response.json()
            except ValueError:
                return {"text": response.text}
        return {}

    def list_repositories(self) -> list:
        """List all repositories configured in Nexus."""
        return self._request("GET", "repositories")

    def get_repository(self, repository_name: str) -> Dict[str, Any]:
        """Get details for a specific repository."""
        return self._request("GET", f"repositories/{repository_name}")

    def list_components(self, repository: str, continuation_token: str = None) -> Dict[str, Any]:
        """List components in a specific repository."""
        params = {"repository": repository}
        if continuation_token:
            params["continuationToken"] = continuation_token
        return self._request("GET", "components", params=params)

    def search_components(self, **kwargs) -> Dict[str, Any]:
        """Search for components."""
        # Filter out None values
        params = {k: v for k, v in kwargs.items() if v is not None}
        return self._request("GET", "search", params=params)

    def search_assets(self, **kwargs) -> Dict[str, Any]:
        """Search for assets."""
        params = {k: v for k, v in kwargs.items() if v is not None}
        return self._request("GET", "search/assets", params=params)
