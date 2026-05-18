import os
import requests
import logging

logger = logging.getLogger(__name__)

class SonarQubeClient:
    def __init__(self, base_url=None, token=None):
        self.base_url = (base_url or os.environ.get("SONARQUBE_URL", "")).rstrip("/")
        if not self.base_url:
            raise ValueError("SONARQUBE_URL environment variable is not set")
        
        self.api_url = f"{self.base_url}/api"
        self.token = token or os.environ.get("SONARQUBE_TOKEN")
        if not self.token:
            raise ValueError("SONARQUBE_TOKEN environment variable is not set")
        
        self.session = requests.Session()
        self.session.auth = (self.token, "")
        self.timeout = 30  # Default timeout

    def _request(self, method, endpoint, **kwargs):
        url = f"{self.api_url}{endpoint}"
        try:
            if "timeout" not in kwargs:
                kwargs["timeout"] = self.timeout
            
            response = self.session.request(
                method,
                url,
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
            logger.error(f"[SonarQube HTTP Error] {e} - {getattr(e.response, 'text', '')}")
            raise
        except requests.exceptions.RequestException as e:
            logger.error(f"[SonarQube Network Error] {e}")
            raise

    def get(self, endpoint, **kwargs):
        return self._request("GET", endpoint, **kwargs)

    def post(self, endpoint, **kwargs):
        return self._request("POST", endpoint, **kwargs)
