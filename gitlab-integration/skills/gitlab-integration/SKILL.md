---
name: gitlab-integration
description: Use when the user wants to interact with GitLab for managing repositories, merge requests, branches, groups, and permissions via the REST API.
version: 2.0.0
author: Hermes Agent
license: MIT
metadata:
  hermes:
    tags: [gitlab, vcs, git, repositories, merge-requests, branches, groups, permissions]
    related_skills: []
---

# GitLab Integration Skill

## Overview

Use this skill to interact with GitLab via the `gitlab-integration` plugin tools. This plugin provides comprehensive management of repositories, merge requests, branches, groups, and permissions using the GitLab REST API v4.

**CRITICAL RULE**: `repo_id` and `group_id` parameters MUST be **NUMBERS (IDs)** and NOT the path of the repository or group. If you only have the name or path, you MUST use the appropriate `_search` tool first to find the correct numeric ID.

## Tool Selection and Usage Guide

Você deve usar as seguintes ferramentas conforme necessário:

### Para repositórios:
- Use `list_repositories()` quando precisar listar todos os repositórios disponíveis.
- Use `list_repositories_search(search_term)` quando precisar pesquisar repositórios por nome, caminho ou descrição. **NÃO** use quando o usuário informar o grupo.
- Use `get_repository_info(repo_id)` quando o usuário quiser informações detalhadas de um repositório específico. Use `list_repositories_search` quando não tiver o `repo_id`.
- Use `list_repository_files(repo_id, path)` quando o usuário quiser ver os arquivos de um diretório em um repositório. Use `list_repositories_search` quando não tiver o `repo_id`. Use `list_group_repositories` se tiver o `group_id` e não tiver o `repo_id`. O parâmetro `path` é opcional.
- Use `search_files_in_repository(repo_id, search)` quando o usuário quiser buscar arquivos por nome em um repositório. Use `list_repositories_search` quando não tiver o `repo_id`. Use `list_group_repositories` se tiver o `group_id` e não tiver o `repo_id`.
- Use `get_raw_file_content(repo_id, file_path)` quando o usuário quiser obter o conteúdo de um arquivo.

### Para merge requests:
- Use `list_merge_requests(repo_id, state)` quando precisar listar os merge requests de um repositório.
   * Use o parâmetro `state` **SOMENTE** se o usuário passar um estado.
   * Os valores possíveis para `state` são: `opened`, `closed`, `locked`, ou `merged`.
   * Quando o usuário passar um estado para listar, traduza para um dos valores possíveis.
   * Use `list_repositories_search` quando não tiver o `repo_id`.
   * Use `list_group_repositories` se tiver o `group_id` e não tiver o `repo_id`.
- Use `create_merge_request(repo_id, source_branch, target_branch, title, description)` quando o usuário quiser criar um novo merge request. `description` é opcional.

### Para branches:
- Use `list_branches(repo_id)` quando o usuário quiser ver todas as branches de um repositório.
- Use `list_repository_tags(repo_id)` quando o usuário quiser ver todas as tags de um repositório.
- Use `create_branch(repo_id, branch_name, source_branch)` quando o usuário quiser criar uma nova branch.

### Para grupos:
- Use `list_groups()` quando precisar listar todos os grupos. Retorne o `id` e o `name`. Só retorne outros campos se o usuário solicitar.
- Use `list_groups_search(search_term)` quando precisar pesquisar um grupo com o id ou nome ou usando um termo ou caminho. Retorne os ids e nomes dos grupos que mais parecerem com o `search_term`.
- Use `list_group_repositories(group_id)` quando precisar listar os repositórios de um grupo específico. Retorne o `id` e `name` de cada repositório. Você deve obter o `group_id` antes com `list_groups_search(search_term)` caso não tenha. **Não faça perguntas para o usuário quando encontrar apenas um grupo com nome parecido com o search_term**. Quando o usuário não informar o nome do grupo, pergunte para ele.
- Use `list_group_repositories_search(group_id, search_term)` quando precisar pesquisar um repositório de um grupo a partir do nome, termo ou caminho do grupo e do repositório. Retorne os ids e nomes dos repositórios que mais parecem com o repositório solicitado. Você deve obter o `group_id` antes com `list_groups_search(search_term)`. **NÃO faça perguntas para o usuário quando encontrar apenas um grupo com nome parecido com o search_term**, use o id dele. Quando encontrar mais de um grupo, pergunte para o usuário qual ele quer; com exceção disso, evite perguntas para o usuário.

### Para permissões:
- Use `check_user_permissions(repo_id, user_id)` quando o usuário quiser verificar permissões de um usuário em um projeto.
- Use `list_project_members(repo_id)` quando o usuário quiser ver os membros de um projeto.

## Local Code Operations (Fallback)

If none of the provided tools satisfy the requirement (e.g., when you need to clone a repository locally to perform complex analysis or multiple edits), use the **standard `git` command** via the `terminal` or `run_shell_command` tool.

**Example: Cloning a repository to a specific local path**
```bash
git clone <web_url> /path/to/local/dir
```
*Note: Use the `web_url` obtained from `get_repository_info` or `list_repositories` for the clone URL.*

## Key Rules
1. **Authentication**: Ensure `GITLAB_URL` and `GITLAB_TOKEN` are set in the environment.
2. **Numeric IDs ONLY**: Always pass numeric integers or numeric strings as `repo_id` and `group_id`. Never pass text paths.
3. **Data Minimization**: The tools automatically filter API responses to return only essential fields. Use this to keep the context window clean.
4. **Safety**: Ask for confirmation before merging or closing Merge Requests, or deleting branches.
