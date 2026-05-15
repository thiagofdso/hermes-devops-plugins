---
name: jenkins-integration
description: Use when the user wants to interact with Jenkins to manage jobs, trigger builds, retrieve logs, and handle node lifecycles via REST API and CLI.
version: 1.0.0
author: Hermes Agent
license: MIT
metadata:
  hermes:
    tags: [jenkins, ci, cd, automation, pipelines, builds, nodes]
    related_skills: []
---

# Jenkins Integration Skill

## Overview

Use this skill to interact with Jenkins via the `jenkins-integration` plugin tools. This plugin combines REST API and CLI capabilities to provide comprehensive management of jobs, builds, agents, and system configuration.

## Tool Selection Guide

| Goal | Recommended Tool | Method |
|------|------------------|--------|
| List jobs or builds | `jenkins_list_jobs` | REST |
| Obter log do console | `jenkins_get_build_log` | REST |
| Disparar um build | `jenkins_build_job` | CLI |
| Gerenciar estado do node | `jenkins_node_lifecycle` | CLI |
| Listar plugins instalados | `jenkins_list_plugins` | CLI |
| Gerenciar views | `jenkins_view_management` | CLI |
| Check job/build status | `jenkins_list_jobs_recursive` | REST (Groovy) |
| Get/Update Job XML | `jenkins_get_job_xml`, `jenkins_update_job` | CLI |
| Clone/Copy a job | `jenkins_copy_job` | CLI |
| Stop a running build | `jenkins_stop_build` | REST (Groovy) |
| Bulk credentials update | `jenkins_bulk_update_credentials` | REST (Groovy) |
| Audit agent pool | `jenkins_audit_agents` | REST (Groovy via `/scriptText`) |
| Consultar Shared Libraries globais | `jenkins_list_shared_libraries` | REST (Groovy via `/scriptText`) |
| Run custom Groovy | `jenkins_run_script` | REST (Groovy) |

## Tool Parameters

| Tool | Required parameters | Optional parameters |
|------|---------------------|---------------------|
| `jenkins_list_jobs` | none | `folder` string: Jenkins folder path. Use empty or omit for root. |
| `jenkins_get_job_xml` | `job_name` string: full Jenkins job name/path. | none |
| `jenkins_update_job` | `job_name` string: job name/path; `xml_content` string: complete XML config. | none |
| `jenkins_copy_job` | `source_name` string: source job; `dest_name` string: destination job. | none |
| `jenkins_build_job` | `job_name` string: job name/path. | `parameters` object: build parameters as key/value pairs. |
| `jenkins_node_lifecycle` | `node_name` string: agent name; `action` string: one of `connect`, `disconnect`, `online`, `offline`. | `message` string: reason/message for the node state change. |
| `jenkins_list_plugins` | none | none |
| `jenkins_view_management` | `action` string: one of `list`, `delete`. | `view_name` string: required when `action` is `delete`. |
| `jenkins_run_script` | `script` string: Groovy script to execute in Jenkins script console. | none |
| `jenkins_stop_build` | `job_path` string: job path; `build_number` integer: build number. | none |
| `jenkins_list_jobs_recursive` | none | `folder_raiz` string: starting folder. Defaults to root. |
| `jenkins_bulk_update_status` | `folder_raiz` string: root folder; `status` string: one of `enabled`, `disabled`. | none |
| `jenkins_bulk_update_credentials` | `folder_raiz` string: root folder; `novo_credential_id` string: replacement credential ID. | none |
| `jenkins_audit_agents` | none | `agent_type` string: one of `vm`, `container`, `all`. Defaults to `all`. Executes the bundled Groovy scripts through `/scriptText`; this requires Jenkins Script Console permission. |
| `jenkins_bulk_stop_queue` | none | none |
| `jenkins_get_build_log` | `job_path` string: job path; `build_number` string: build number or `lastBuild`. | none |
| `jenkins_list_shared_libraries` | none | none. Lists Global Shared Libraries configured in Jenkins with name, default version, flags, retriever type, SCM type, remote, credentials ID, and SCM traits when available. Executes through `/scriptText`; this requires Jenkins Script Console permission. |

## Key Rules

1. **Path Handling**:
   - For all tools, use the standard Jenkins job path (e.g., `folder/subfolder/my-job`).
   - The plugin automatically handles the conversion to REST (`/job/` segments) or CLI formats.
2. **Configuration Updates**:
   - Always retrieve the XML first using `jenkins_get_job_xml` before attempting to `jenkins_update_job`.
3. **Safety First**:
   - Ask for user confirmation before executing destructive actions or bulk updates (`bulk_update_status`, `bulk_update_credentials`, `jenkins_run_script`).
4. **Environment**:
   - Ensure `JENKINS_URL`, `JENKINS_USER`, and `JENKINS_PASS` are set.

## Example Workflows

### Update Retention Policy
1. Call `jenkins_get_job_xml(job_name="my-app/ci")`.
2. Analyze the XML and modify the retention settings.
3. Call `jenkins_update_job(job_name="my-app/ci", xml_content="<new-xml>...")`.

### Stop Hanging Builds
1. Call `jenkins_list_jobs_recursive(folder_raiz="production")` to identify building jobs.
2. Call `jenkins_stop_build(job_path="production/deploy-job", build_number=123)`.
