from sonarqube_integration import schemas

def test_search_projects_schema():
    assert schemas.SEARCH_PROJECTS["name"] == "search_projects"
    assert "query" in schemas.SEARCH_PROJECTS["parameters"]["properties"]

def test_get_project_metrics_schema():
    assert schemas.GET_PROJECT_METRICS["name"] == "get_project_metrics"
    assert "project_key" in schemas.GET_PROJECT_METRICS["parameters"]["properties"]

def test_get_quality_gate_status_schema():
    assert schemas.GET_QUALITY_GATE_STATUS["name"] == "get_quality_gate_status"
    assert "project_key" in schemas.GET_QUALITY_GATE_STATUS["parameters"]["properties"]

def test_search_issues_schema():
    assert schemas.SEARCH_ISSUES["name"] == "search_issues"
    assert "project_key" in schemas.SEARCH_ISSUES["parameters"]["properties"]
    assert "issue_types" in schemas.SEARCH_ISSUES["parameters"]["properties"]
