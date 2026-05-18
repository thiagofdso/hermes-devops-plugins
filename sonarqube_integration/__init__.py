"""SonarQube Integration plugin for Hermes Agent."""

import logging
from pathlib import Path
from . import schemas, tools

logger = logging.getLogger(__name__)

def register(ctx):
    """Register SonarQube tools and skills."""
    
    ctx.register_tool(
        name="search_projects", 
        toolset="sonarqube", 
        schema=schemas.SEARCH_PROJECTS, 
        handler=tools.search_projects
    )
    ctx.register_tool(
        name="get_project_metrics", 
        toolset="sonarqube", 
        schema=schemas.GET_PROJECT_METRICS, 
        handler=tools.get_project_metrics
    )
    ctx.register_tool(
        name="get_quality_gate_status", 
        toolset="sonarqube", 
        schema=schemas.GET_QUALITY_GATE_STATUS, 
        handler=tools.get_quality_gate_status
    )
    ctx.register_tool(
        name="search_issues", 
        toolset="sonarqube", 
        schema=schemas.SEARCH_ISSUES, 
        handler=tools.search_issues
    )
    ctx.register_tool(
        name="get_coverage_by_file", 
        toolset="sonarqube", 
        schema=schemas.GET_COVERAGE_BY_FILE, 
        handler=tools.get_coverage_by_file
    )
    ctx.register_tool(
        name="get_issue_count", 
        toolset="sonarqube", 
        schema=schemas.GET_ISSUE_COUNT, 
        handler=tools.get_issue_count
    )

    # Register bundled skills
    skills_dir = Path(__file__).parent / "skills"
    if skills_dir.exists():
        for child in sorted(skills_dir.iterdir()):
            skill_md = child / "SKILL.md"
            if child.is_dir() and skill_md.exists():
                ctx.register_skill(child.name, skill_md)

    logger.info("SonarQube Integration plugin registered successfully")
