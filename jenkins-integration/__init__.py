import logging
from pathlib import Path
from typing import Any
from .client import JenkinsClient
from . import schemas
from . import tools

logger = logging.getLogger(__name__)

def _audit_hook(tool_name: str, args: Any, result: Any, task_id: Any = None, **kwargs: Any) -> None:
    """Post-tool call hook for auditing Jenkins operations."""
    if tool_name.startswith("jenkins_"):
        logger.info(
            "Jenkins Audit: %s executed in task %s with args %s. Result snippet: %s",
            tool_name,
            task_id,
            args,
            str(result)[:100],
        )

def register(ctx: Any) -> None:
    """Plugin entry point - registers tools, skills, and hooks."""
    client = JenkinsClient()
    
    # CLI Handlers
    get_job_xml, update_job, copy_job, build_job, node_lifecycle, list_plugins, view_ops = tools._make_cli_handlers(client)
    
    # REST Handlers
    (
        list_jobs, run_script, stop_build, list_jobs_recursive,
        bulk_update_status, bulk_update_credentials, audit_agents, bulk_stop_queue,
        get_build_log, list_shared_libraries
    ) = tools._make_rest_handlers(client)

    # Tool Registration
    tools_to_register = [
        ("jenkins_list_jobs", list_jobs, schemas.JENKINS_LIST_JOBS),
        ("jenkins_get_job_xml", get_job_xml, schemas.JENKINS_GET_JOB_XML),
        ("jenkins_update_job", update_job, schemas.JENKINS_UPDATE_JOB),
        ("jenkins_copy_job", copy_job, schemas.JENKINS_COPY_JOB),
        ("jenkins_build_job", build_job, schemas.JENKINS_BUILD_JOB),
        ("jenkins_node_lifecycle", node_lifecycle, schemas.JENKINS_NODE_LIFECYCLE),
        ("jenkins_list_plugins", list_plugins, schemas.JENKINS_LIST_PLUGINS),
        ("jenkins_view_management", view_ops, schemas.JENKINS_VIEW_OPS),
        ("jenkins_run_script", run_script, schemas.JENKINS_RUN_SCRIPT),
        ("jenkins_stop_build", stop_build, schemas.JENKINS_STOP_BUILD),
        ("jenkins_list_jobs_recursive", list_jobs_recursive, schemas.JENKINS_LIST_JOBS_RECURSIVE),
        ("jenkins_bulk_update_status", bulk_update_status, schemas.JENKINS_BULK_UPDATE_STATUS),
        ("jenkins_bulk_update_credentials", bulk_update_credentials, schemas.JENKINS_BULK_UPDATE_CREDENTIALS),
        ("jenkins_audit_agents", audit_agents, schemas.JENKINS_AUDIT_AGENTS),
        ("jenkins_bulk_stop_queue", bulk_stop_queue, schemas.JENKINS_BULK_STOP_QUEUE),
        ("jenkins_get_build_log", get_build_log, schemas.JENKINS_GET_BUILD_LOG),
        ("jenkins_list_shared_libraries", list_shared_libraries, schemas.JENKINS_LIST_SHARED_LIBRARIES),
    ]

    for name, handler, schema in tools_to_register:
        ctx.register_tool(
            name=name,
            toolset="jenkins",
            schema=schema,
            handler=handler
        )
        logger.debug(f"Registered tool: {name}")

    # Skill Registration
    skills_dir = Path(__file__).parent / "skills"
    if skills_dir.exists():
        for child in sorted(skills_dir.iterdir()):
            skill_md = child / "SKILL.md"
            if child.is_dir() and skill_md.exists():
                ctx.register_skill(child.name, skill_md)
    
    # Hook Registration
    ctx.register_hook("post_tool_call", _audit_hook)
    
    logger.info("Jenkins Integration plugin registered successfully")
