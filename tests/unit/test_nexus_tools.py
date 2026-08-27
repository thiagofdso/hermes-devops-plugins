import pytest
import json
from unittest.mock import patch, MagicMock
from nexus_integration.tools import nexus_list_repositories, nexus_search_components, nexus_search_assets

@patch("nexus_integration.tools.NexusClient")
def test_nexus_list_repositories(mock_client_class):
    mock_client = MagicMock()
    mock_client.list_repositories.return_value = [{"name": "maven-releases", "format": "maven2"}]
    mock_client_class.return_value = mock_client
    
    result = nexus_list_repositories()
    data = json.loads(result)
    
    assert len(data) == 1
    assert data[0]["name"] == "maven-releases"
    mock_client.list_repositories.assert_called_once()

@patch("nexus_integration.tools.NexusClient")
def test_nexus_list_repositories_error(mock_client_class):
    mock_client_class.side_effect = Exception("Connection failed")
    
    result = nexus_list_repositories()
    data = json.loads(result)
    
    assert "error" in data
    assert "Connection failed" in data["error"]

@patch("nexus_integration.tools.NexusClient")
def test_nexus_search_components(mock_client_class):
    mock_client = MagicMock()
    mock_client.search_components.return_value = {
        "items": [
            {
                "id": "123",
                "repository": "maven-releases",
                "format": "maven2",
                "group": "com.example",
                "name": "test-app",
                "version": "1.0.0",
                "assets": [{"path": "com/example/test-app/1.0.0/test-app.jar", "downloadUrl": "http://example.com/test-app.jar"}]
            }
        ]
    }
    mock_client_class.return_value = mock_client
    
    result = nexus_search_components(group="com.example", name="test-app")
    data = json.loads(result)
    
    assert len(data) == 1
    assert data[0]["group"] == "com.example"
    assert data[0]["assets"][0]["path"] == "com/example/test-app/1.0.0/test-app.jar"
    mock_client.search_components.assert_called_once_with(group="com.example", name="test-app")

@patch("nexus_integration.tools.NexusClient")
def test_nexus_search_assets(mock_client_class):
    mock_client = MagicMock()
    mock_client.search_assets.return_value = {
        "items": [
            {
                "id": "abc",
                "repository": "maven-releases",
                "format": "maven2",
                "path": "com/example/test-app/1.0.0/test-app.jar",
                "downloadUrl": "http://example.com/test-app.jar",
                "checksum": {"md5": "d41d8cd98f00b204e9800998ecf8427e"},
                "fileSize": 1024
            }
        ]
    }
    mock_client_class.return_value = mock_client
    
    result = nexus_search_assets(repository="maven-releases")
    data = json.loads(result)
    
    assert len(data) == 1
    assert data[0]["path"] == "com/example/test-app/1.0.0/test-app.jar"
    assert data[0]["checksum"]["md5"] == "d41d8cd98f00b204e9800998ecf8427e"
    mock_client.search_assets.assert_called_once_with(repository="maven-releases")
