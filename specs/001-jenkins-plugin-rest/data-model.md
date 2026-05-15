# Data Model: Jenkins Integration Plugin

## Entities

### JenkinsClient
- Abstração central para chamadas REST e comandos CLI.

### PluginSkill (`skill.md`)
Documentação de uso das **Ferramentas do Plugin**:
1. **Mapeamento de Tarefa para Ferramenta**:
   - Para monitoramento e status rápido → `jenkins_list_jobs`, `jenkins_get_build_info`.
   - Para obter/alterar configuração XML → `jenkins_get_job_xml`, `jenkins_update_job`.
   - Para clonar pipelines → `jenkins_copy_job`.
   - Para operações em lote e administrativas avançadas → `jenkins_list_jobs_recursive`, `jenkins_bulk_update_credentials`, etc.
2. **Guia de Parâmetros**:
   - Como formatar o `job_path` (ex: usar nomes simples ou caminhos relativos).
   - Explicação de que o plugin gerencia internamente a conversão para o formato REST (`/job/`) ou CLI.
3. **Fluxos de Trabalho**:
   - Exemplo: "Primeiro use `jenkins_get_job_xml`, depois modifique o conteúdo e use `jenkins_update_job`".
4. **Segurança e Confirmação**:
   - Quais ferramentas exigem confirmação do usuário antes da execução (ex: `jenkins_stop_build`, `jenkins_run_script`).

## Operations & Script Mappings
(Mantido o mapeamento técnico das ferramentas para os backends REST/CLI/Scripts)
