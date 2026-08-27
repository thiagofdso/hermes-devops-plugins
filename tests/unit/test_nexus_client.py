import pytest
import os
from unittest.mock import patch, MagicMock
from nexus_integration.client import NexusClient

@pytest.fixture
def mock_env():
    with patch.dict(os.environ, {
        "NEXUS_URL": "http://nexus.example.com",
        "NEXUS_USER": "admin",
        "NEXUS_PASSWORD": "password"
    }):
        yield

@pytest.fixture
def client(mock_env):
    return NexusClient()

def test_client_init_missing_url():
    with patch.dict(os.environ, {}, clear=True):
        with pytest.raises(ValueError, match="NEXUS_URL is not configured"):
            NexusClient()

def test_client_request_success(client):
    with patch("requests.Session.request") as mock_req:
        mock_resp = MagicMock()
        mock_resp.json.return_value = {"status": "ok"}
        mock_resp.content = b'{"status": "ok"}'
        mock_req.return_value = mock_resp
        
        result = client._request("GET", "status")
        
        assert result == {"status": "ok"}
        mock_req.assert_called_once_with("GET", "http://nexus.example.com/service/rest/v1/status")
        assert client.session.verify is False
