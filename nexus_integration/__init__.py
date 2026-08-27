"""Nexus Integration plugin for Hermes Agent."""

import logging
from pathlib import Path
from . import schemas, tools

logger = logging.getLogger(__name__)

def register(ctx):
    """Register Nexus tools and skills."""
    
    # Tool Registration
    ctx.register_tool(
        name="nexus_list_repositories",
        toolset="nexus",
        schema=schemas.NEXUS_LIST_REPOSITORIES,
        handler=tools.nexus_list_repositories,
    )
    ctx.register_tool(
        name="nexus_get_repository",
        toolset="nexus",
        schema=schemas.NEXUS_GET_REPOSITORY,
        handler=tools.nexus_get_repository,
    )
    ctx.register_tool(
        name="nexus_list_components",
        toolset="nexus",
        schema=schemas.NEXUS_LIST_COMPONENTS,
        handler=tools.nexus_list_components,
    )
    ctx.register_tool(
        name="nexus_search_components",
        toolset="nexus",
        schema=schemas.NEXUS_SEARCH_COMPONENTS,
        handler=tools.nexus_search_components,
    )
    ctx.register_tool(
        name="nexus_search_assets",
        toolset="nexus",
        schema=schemas.NEXUS_SEARCH_ASSETS,
        handler=tools.nexus_search_assets,
    )

    # Skill Registration
    skills_dir = Path(__file__).parent / "skills"
    if skills_dir.exists():
        for child in sorted(skills_dir.iterdir()):
            skill_md = child / "SKILL.md"
            if child.is_dir() and skill_md.exists():
                ctx.register_skill(child.name, skill_md)
                logger.debug(f"Registered skill: {child.name}")

    logger.info("Nexus Integration plugin registered successfully")
