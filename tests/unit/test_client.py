import responses
from sonarqube_integration.client import SonarQubeClient

def test_search_projects_client(mocked_responses, client):
    mocked_responses.add(
        responses.GET,
        "http://sonar.example.com/api/projects/search",
        json={"components": [{"key": "project-1", "name": "Project 1"}]},
        status=200
    )
    
    result = client.get("/projects/search")
    assert result["components"][0]["key"] == "project-1"

def test_get_project_metrics_client(mocked_responses, client):
    mocked_responses.add(
        responses.GET,
        "http://sonar.example.com/api/measures/component",
        json={"component": {"measures": [{"metric": "coverage", "value": "85.0"}]}},
        status=200
    )
    
    result = client.get("/measures/component", params={"component": "p1", "metricKeys": "coverage"})
    assert result["component"]["measures"][0]["value"] == "85.0"

def test_get_quality_gate_status_client(mocked_responses, client):
    mocked_responses.add(
        responses.GET,
        "http://sonar.example.com/api/qualitygates/project_status",
        json={"projectStatus": {"status": "OK"}},
        status=200
    )
    
    result = client.get("/qualitygates/project_status", params={"projectKey": "p1"})
    assert result["projectStatus"]["status"] == "OK"

def test_search_issues_client(mocked_responses, client):
    mocked_responses.add(
        responses.GET,
        "http://sonar.example.com/api/issues/search",
        json={"issues": [{"key": "issue-1", "message": "Bug here"}]},
        status=200
    )
    
    result = client.get("/issues/search", params={"componentKeys": "p1"})
    assert result["issues"][0]["message"] == "Bug here"
