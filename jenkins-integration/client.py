import os
import subprocess
import requests
import logging
from pathlib import Path
from typing import Any, Optional, Dict

logger = logging.getLogger(__name__)

class JenkinsClient:
    def __init__(self):
        self.base_url = os.getenv("JENKINS_URL", "").rstrip("/")
        self.user = os.getenv("JENKINS_USER", "")
        self.password = os.getenv("JENKINS_PASS", "")
        self.verify_ssl = False  # Match -noCertificateCheck / -k behavior

    def _get_auth(self):
        return (self.user, self.password)

    def rest_get(self, endpoint: str, params: Optional[Dict] = None) -> Any:
        url = f"{self.base_url}/{endpoint.lstrip('/')}"
        response = requests.get(
            url, 
            auth=self._get_auth(), 
            params=params, 
            verify=self.verify_ssl
        )
        response.raise_for_status()
        return response.json()

    def rest_post_script(self, script: str) -> str:
        url = f"{self.base_url}/scriptText"
        response = requests.post(
            url, 
            auth=self._get_auth(), 
            data={"script": script}, 
            verify=self.verify_ssl
        )
        response.raise_for_status()
        return response.text

    def run_cli(self, command: list[str], input_data: Optional[str] = None) -> str:
        """
        Executes jenkins_cli commands.
        Uses the 'jenkins_cli' environment function style.
        """
        cli_jar = os.getenv("JENKINS_CLI", "jenkins-cli.jar")
        base_cmd = [
            "java", "-jar", cli_jar,
            "-auth", f"{self.user}:{self.password}",
            "-noCertificateCheck",
            "-s", self.base_url
        ]
        full_cmd = base_cmd + command
        
        result = subprocess.run(
            full_cmd,
            input=input_data,
            text=True,
            capture_output=True,
            check=True
        )
        return result.stdout

class ScriptHelper:
    @staticmethod
    def load_script(name: str) -> str:
        script_path = Path(__file__).parent / "data" / name
        if not script_path.exists():
            # Try subdirectories like lote-jenkins
            for p in (Path(__file__).parent / "data").rglob(name):
                return p.read_text()
            raise FileNotFoundError(f"Script {name} not found in data directory")
        return script_path.read_text()

    @staticmethod
    def template_script(script: str, variables: Dict[str, Any]) -> str:
        # Simple replacement for common patterns in ref-skills
        # Example: def jobName = "..." -> def jobName = "{value}"
        for key, value in variables.items():
            # Handle config map style: folderRaiz: 'sandbox'
            script = script.replace(f"{key}: '{key}'", f"{key}: '{value}'")
            # Handle direct variable style: def jobName = "..."
            script = script.replace(f"def {key} = \"{key}\"", f"def {key} = \"{value}\"")
            # Fallback for simpler replacements
            script = script.replace(f"{{{{{key}}}}}", str(value))
        return script

def convert_path_to_rest(path: str) -> str:
    """Converts 'folder/sub/job' to 'job/folder/job/sub/job/job'"""
    if not path:
        return ""
    parts = path.strip("/").split("/")
    return "/".join([f"job/{p}" for p in parts])
