import logging
import requests
from typing import Any, Dict
from .client import JenkinsClient, ScriptHelper, convert_path_to_rest

logger = logging.getLogger(__name__)

def _make_cli_handlers(client: JenkinsClient):
    def get_job_xml(args: Dict[str, Any], **kwargs: Any) -> str:
        job_name = args["job_name"]
        return client.run_cli(["get-job", job_name])

    def update_job(args: Dict[str, Any], **kwargs: Any) -> str:
        job_name = args["job_name"]
        xml_content = args["xml_content"]
        return client.run_cli(["update-job", job_name], input_data=xml_content)

    def copy_job(args: Dict[str, Any], **kwargs: Any) -> str:
        source = args["source_name"]
        dest = args["dest_name"]
        return client.run_cli(["copy-job", source, dest])

    def build_job(args: Dict[str, Any], **kwargs: Any) -> str:
        job_name = args["job_name"]
        params = args.get("parameters", {})
        cli_cmd = ["build", job_name]
        if params:
            for k, v in params.items():
                cli_cmd.extend(["-p", f"{k}={v}"])
        return client.run_cli(cli_cmd)

    def node_lifecycle(args: Dict[str, Any], **kwargs: Any) -> str:
        node = args["node_name"]
        action = args["action"]
        msg = args.get("message", "")
        cmd = [f"{action}-node", node]
        if msg:
            cmd.extend(["-m", msg])
        return client.run_cli(cmd)

    def list_plugins(args: Dict[str, Any], **kwargs: Any) -> str:
        return client.run_cli(["list-plugins"])

    def view_ops(args: Dict[str, Any], **kwargs: Any) -> str:
        action = args["action"]
        if action == "list":
            return client.run_cli(["list-views"])
        else:
            return client.run_cli(["delete-view", args["view_name"]])

    return get_job_xml, update_job, copy_job, build_job, node_lifecycle, list_plugins, view_ops

def _make_rest_handlers(client: JenkinsClient):
    def list_jobs(args: Dict[str, Any], **kwargs: Any) -> Dict[str, Any]:
        folder = args.get("folder", "")
        endpoint = f"{convert_path_to_rest(folder)}/api/json" if folder else "api/json"
        return client.rest_get(endpoint)

    def run_script(args: Dict[str, Any], **kwargs: Any) -> str:
        script = args["script"]
        return client.rest_post_script(script)

    def stop_build(args: Dict[str, Any], **kwargs: Any) -> str:
        job_path = args["job_path"]
        build_number = args["build_number"]
        script = ScriptHelper.load_script("pararJob.groovy")
        templated = ScriptHelper.template_script(script, {
            "jobName": job_path,
            "buildNum": build_number
        })
        return client.rest_post_script(templated)

    def list_jobs_recursive(args: Dict[str, Any], **kwargs: Any) -> str:
        folder_raiz = args.get("folder_raiz", "")
        script = ScriptHelper.load_script("listarStatusJobs.groovy")
        templated = ScriptHelper.template_script(script, {"folderRaiz": folder_raiz})
        return client.rest_post_script(templated)

    def bulk_update_status(args: Dict[str, Any], **kwargs: Any) -> str:
        folder_raiz = args["folder_raiz"]
        status = args["status"]
        script = ScriptHelper.load_script("atualizarStatusPipelines.groovy")
        templated = ScriptHelper.template_script(script, {
            "folderRaiz": folder_raiz,
            "status": status
        })
        return client.rest_post_script(templated)

    def bulk_update_credentials(args: Dict[str, Any], **kwargs: Any) -> str:
        folder_raiz = args["folder_raiz"]
        novo_credential_id = args["novo_credential_id"]
        script = ScriptHelper.load_script("atualizarCredencialPipelines.groovy")
        templated = ScriptHelper.template_script(script, {
            "folderRaiz": folder_raiz,
            "novoCredentialId": novo_credential_id
        })
        return client.rest_post_script(templated)

    def audit_agents(args: Dict[str, Any], **kwargs: Any) -> str:
        agent_type = args.get("agent_type", "all")
        results = []
        if agent_type in ["vm", "all"]:
            script = ScriptHelper.load_script("listarAgentesVM.groovy")
            results.append("VM Agents:\n" + client.rest_post_script(script))
        if agent_type in ["container", "all"]:
            script = ScriptHelper.load_script("listarAgentesContainer.groovy")
            results.append("Container Agents:\n" + client.rest_post_script(script))
        return "\n\n".join(results)

    def bulk_stop_queue(args: Dict[str, Any], **kwargs: Any) -> str:
        script = ScriptHelper.load_script("pararJobs.groovy")
        return client.rest_post_script(script)

    def get_build_log(args: Dict[str, Any], **kwargs: Any) -> str:
        job_path = args["job_path"]
        build_num = args["build_number"]
        endpoint = f"{convert_path_to_rest(job_path)}/{build_num}/consoleText"
        # consoleText returns plain text, so we use a different helper if needed or just handle it
        url = f"{client.base_url}/{endpoint.lstrip('/')}"
        response = requests.get(url, auth=client._get_auth(), verify=client.verify_ssl)
        response.raise_for_status()
        return response.text

    def list_shared_libraries(args: Dict[str, Any], **kwargs: Any) -> str:
        script = ScriptHelper.load_script("listarSharedLibraries.groovy")
        return client.rest_post_script(script)

    return (
        list_jobs, run_script, stop_build, list_jobs_recursive,
        bulk_update_status, bulk_update_credentials, audit_agents, bulk_stop_queue,
        get_build_log, list_shared_libraries
    )
