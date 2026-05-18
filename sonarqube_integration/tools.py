import json
import logging
from .client import SonarQubeClient

logger = logging.getLogger(__name__)

def search_projects(args, **kwargs):
    query = args.get("query")
    client = SonarQubeClient()
    params = {}
    if query:
        params["q"] = query
    
    try:
        response = client.get("/projects/search", params=params)
        projects = response.get("components", [])
        result = [f"{p['key']} - {p['name']}" for p in projects]
        return json.dumps(result)
    except Exception as e:
        return json.dumps({"error": str(e)})

def get_project_metrics(args, **kwargs):
    project_key = args.get("project_key")
    client = SonarQubeClient()
    metrics = "coverage,bugs,vulnerabilities,code_smells,sqale_index,duplicated_lines_density"
    params = {
        "component": project_key,
        "metricKeys": metrics
    }
    
    try:
        response = client.get("/measures/component", params=params)
        measures = response.get("component", {}).get("measures", [])
        result = "\n".join([f"{m['metric']}: {m['value']}" for m in measures])
        return json.dumps(result)
    except Exception as e:
        return json.dumps({"error": str(e)})

def get_quality_gate_status(args, **kwargs):
    project_key = args.get("project_key")
    client = SonarQubeClient()
    try:
        response = client.get("/qualitygates/project_status", params={"projectKey": project_key})
        status_data = response.get("projectStatus", {})
        
        status = status_data.get("status", "UNKNOWN")
        conditions = status_data.get("conditions", [])
        
        lines = [f"Status: {status}"]
        for cond in conditions:
            lines.append(f"- {cond['metricKey']}: {cond['status']} ({cond.get('actualValue', 'N/A')})")
        
        result = "\n".join(lines)
        return json.dumps(result)
    except Exception as e:
        return json.dumps({"error": str(e)})

def search_issues(args, **kwargs):
    project_key = args.get("project_key")
    issue_types = args.get("issue_types")
    statuses = args.get("statuses")
    page = args.get("page", 1)
    page_size = args.get("page_size", 50)
    
    client = SonarQubeClient()
    params = {
        "componentKeys": project_key,
        "p": page,
        "ps": page_size
    }
    if issue_types:
        params["types"] = issue_types
    if statuses:
        params["statuses"] = statuses
        
    try:
        response = client.get("/issues/search", params=params)
        issues = response.get("issues", [])
        
        lines = []
        for issue in issues:
            line = f"[{issue['key']}] {issue['type']} - {issue['severity']}: {issue['message']} (at {issue['component']})"
            lines.append(line)
            
        result = "\n".join(lines) if lines else "No issues found."
        return json.dumps(result)
    except Exception as e:
        return json.dumps({"error": str(e)})

def get_coverage_by_file(args, **kwargs):
    project_key = args.get("project_key")
    page = args.get("page", 1)
    page_size = args.get("page_size", 50)
    
    client = SonarQubeClient()
    params = {
        "component": project_key,
        "metricKeys": "coverage",
        "qualifiers": "FIL",
        "p": page,
        "ps": page_size
    }
    
    try:
        response = client.get("/measures/component_tree", params=params)
        components = response.get("components", [])
        
        lines = []
        for comp in components:
            measures = comp.get("measures", [])
            coverage = "N/A"
            for m in measures:
                if m["metric"] == "coverage":
                    coverage = f"{m['value']}%"
                    break
            lines.append(f"{comp['path']}: {coverage}")
            
        result = "\n".join(lines) if lines else "No files with coverage found."
        return json.dumps(result)
    except Exception as e:
        return json.dumps({"error": str(e)})

def get_issue_count(args, **kwargs):
    project_key = args.get("project_key")
    issue_types = args.get("issue_types")
    statuses = args.get("statuses")
    
    client = SonarQubeClient()
    params = {
        "componentKeys": project_key,
        "ps": 1
    }
    if issue_types:
        params["types"] = issue_types
    if statuses:
        params["statuses"] = statuses
        
    try:
        response = client.get("/issues/search", params=params)
        total = response.get("paging", {}).get("total", 0)
        result = f"Total issues: {total}"
        return json.dumps(result)
    except Exception as e:
        return json.dumps({"error": str(e)})
