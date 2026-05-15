import os
import requests
import urllib3
import logging

# Silence insecure request warnings if SSL verification is disabled
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

logger = logging.getLogger(__name__)

class GitLabClient:
    def __init__(self):
        self.base_url = os.environ.get("GITLAB_URL", "").rstrip("/")
        if not self.base_url:
            raise ValueError("GITLAB_URL environment variable is not set")
        
        self.api_url = f"{self.base_url}/api/v4"
        self.token = os.environ.get("GITLAB_TOKEN")
        if not self.token:
            raise ValueError("GITLAB_TOKEN environment variable is not set")
        
        verify_env = os.environ.get("VERIFY_SSL", "True").strip().lower()
        self.verify_ssl = verify_env not in ("false", "0", "no", "n")
        
        try:
            self.timeout = int(os.environ.get("REQUEST_TIMEOUT", "120"))
        except ValueError:
            self.timeout = 120
            
        self.session = requests.Session()
        self.session.headers.update({
            "Private-Token": self.token,
            "Content-Type": "application/json",
        })

    def _request(self, method, endpoint, **kwargs):
        url = f"{self.api_url}{endpoint}"
        try:
            # Merge timeout if not provided in kwargs
            if "timeout" not in kwargs:
                kwargs["timeout"] = self.timeout
            
            response = self.session.request(
                method,
                url,
                verify=self.verify_ssl,
                **kwargs
            )
            response.raise_for_status()
            
            if response.text:
                try:
                    return response.json()
                except ValueError:
                    return response.text
            return None
        except requests.exceptions.HTTPError as e:
            logger.error(f"[GitLab HTTP Error] {e} - {getattr(e.response, 'text', '')}")
            raise
        except requests.exceptions.RequestException as e:
            logger.error(f"[GitLab Network Error] {e}")
            raise

    def get(self, endpoint, **kwargs):
        return self._request("GET", endpoint, **kwargs)

    def post(self, endpoint, **kwargs):
        return self._request("POST", endpoint, **kwargs)

    def put(self, endpoint, **kwargs):
        return self._request("PUT", endpoint, **kwargs)

    def delete(self, endpoint, **kwargs):
        return self._request("DELETE", endpoint, **kwargs)

    def get_raw(self, endpoint, **kwargs):
        """Specifically for endpoints returning raw text (like file contents)."""
        url = f"{self.api_url}{endpoint}"
        try:
            if "timeout" not in kwargs:
                kwargs["timeout"] = self.timeout
                
            response = self.session.request(
                "GET",
                url,
                verify=self.verify_ssl,
                **kwargs
            )
            response.raise_for_status()
            return response.text
        except requests.exceptions.RequestException as e:
            logger.error(f"[GitLab Raw Request Error] {e}")
            raise
