from sonarqube_integration import tools
from unittest.mock import patch, MagicMock
import json

@patch("sonarqube_integration.tools.SonarQubeClient")
def test_search_projects_tool(mock_client_class):
    mock_client = MagicMock()
    mock_client_class.return_value = mock_client
    mock_client.get.return_value = {"components": [{"key": "p1", "name": "P1"}]}
    
    result_json = tools.search_projects({"query": "test"})
    result = json.loads(result_json)
    
    assert any("p1" in item for item in result)
    mock_client.get.assert_called_with("/projects/search", params={"q": "test"})

@patch("sonarqube_integration.tools.SonarQubeClient")
def test_get_project_metrics_tool(mock_client_class):
    mock_client = MagicMock()
    mock_client_class.return_value = mock_client
    mock_client.get.return_value = {
        "component": {
            "measures": [
                {"metric": "coverage", "value": "85.0"},
                {"metric": "bugs", "value": "5"}
            ]
        }
    }
    
    result_json = tools.get_project_metrics({"project_key": "p1"})
    result = json.loads(result_json)
    
    assert "coverage: 85.0" in result
    assert "bugs: 5" in result

@patch("sonarqube_integration.tools.SonarQubeClient")
def test_get_quality_gate_status_tool(mock_client_class):
    mock_client = MagicMock()
    mock_client_class.return_value = mock_client
    mock_client.get.return_value = {
        "projectStatus": {
            "status": "OK",
            "conditions": [
                {"metricKey": "coverage", "status": "OK", "actualValue": "85.0"}
            ]
        }
    }
    
    result_json = tools.get_quality_gate_status({"project_key": "p1"})
    result = json.loads(result_json)
    
    assert "Status: OK" in result
    assert "coverage: OK (85.0)" in result

@patch("sonarqube_integration.tools.SonarQubeClient")
def test_search_issues_tool(mock_client_class):
    mock_client = MagicMock()
    mock_client_class.return_value = mock_client
    mock_client.get.return_value = {
        "issues": [
            {"key": "i1", "type": "BUG", "severity": "MAJOR", "message": "Bug message", "component": "file.py"}
        ]
    }
    
    result_json = tools.search_issues({"project_key": "p1", "issue_types": "BUG"})
    result = json.loads(result_json)
    
    assert "i1" in result
    assert "Bug message" in result
