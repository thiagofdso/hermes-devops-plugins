# JSON Schemas for Jenkins Integration tools

JENKINS_LIST_JOBS = {
    "type": "object",
    "description": "Lista jobs em uma pasta específica ou na raiz do Jenkins.",
    "properties": {
        "folder": {"type": "string", "description": "Caminho da pasta (opcional)"}
    }
}

JENKINS_GET_JOB_XML = {
    "type": "object",
    "description": "Obtém a configuração XML bruta de um job via CLI.",
    "properties": {
        "job_name": {"type": "string", "description": "Nome completo do job"}
    },
    "required": ["job_name"]
}

JENKINS_UPDATE_JOB = {
    "type": "object",
    "description": "Atualiza a configuração XML de um job existente via CLI.",
    "properties": {
        "job_name": {"type": "string", "description": "Nome do job"},
        "xml_content": {"type": "string", "description": "Conteúdo XML completo"}
    },
    "required": ["job_name", "xml_content"]
}

JENKINS_COPY_JOB = {
    "type": "object",
    "description": "Copia um job existente para um novo nome via CLI (clonagem atômica).",
    "properties": {
        "source_name": {"type": "string", "description": "Job de origem"},
        "dest_name": {"type": "string", "description": "Novo nome do job"}
    },
    "required": ["source_name", "dest_name"]
}

JENKINS_RUN_SCRIPT = {
    "type": "object",
    "description": "Executa um script Groovy arbitrário no console de script do Jenkins via REST.",
    "properties": {
        "script": {"type": "string", "description": "Script Groovy para executar"}
    },
    "required": ["script"]
}

JENKINS_STOP_BUILD = {
    "type": "object",
    "description": "Interrompe/Aborta um build em execução.",
    "properties": {
        "job_path": {"type": "string", "description": "Caminho do job"},
        "build_number": {"type": "integer", "description": "Número do build"}
    },
    "required": ["job_path", "build_number"]
}

JENKINS_LIST_JOBS_RECURSIVE = {
    "type": "object",
    "description": "Lista recursivamente todos os jobs e seus status a partir de uma pasta raiz.",
    "properties": {
        "folder_raiz": {"type": "string", "default": "", "description": "Pasta inicial"}
    }
}

JENKINS_BULK_UPDATE_STATUS = {
    "type": "object",
    "description": "Habilita ou desabilita todos os Multibranch Pipelines em uma pasta recursivamente.",
    "properties": {
        "folder_raiz": {"type": "string", "description": "Pasta raiz"},
        "status": {"type": "string", "enum": ["enabled", "disabled"], "description": "Status desejado"}
    },
    "required": ["folder_raiz", "status"]
}

JENKINS_BULK_UPDATE_CREDENTIALS = {
    "type": "object",
    "description": "Atualiza o ID da credencial em Organization Folders e Multibranch Pipelines recursivamente.",
    "properties": {
        "folder_raiz": {"type": "string", "description": "Pasta raiz"},
        "novo_credential_id": {"type": "string", "description": "Novo ID da credencial"}
    },
    "required": ["folder_raiz", "novo_credential_id"]
}

JENKINS_AUDIT_AGENTS = {
    "type": "object",
    "description": "Realiza auditoria de agentes (VMs e Containers) via scripts Groovy no /scriptText, listando labels e tipos de launcher.",
    "properties": {
        "agent_type": {"type": "string", "enum": ["vm", "container", "all"], "default": "all", "description": "Tipo de agente para auditar"}
    }
}

JENKINS_BULK_STOP_QUEUE = {
    "type": "object",
    "description": "Cancela todos os itens que estão aguardando na fila do Jenkins.",
    "properties": {}
}

JENKINS_GET_BUILD_LOG = {
    "type": "object",
    "description": "Obtém o log de console (output) de um build específico via REST.",
    "properties": {
        "job_path": {"type": "string", "description": "Caminho do job"},
        "build_number": {"type": "string", "description": "Número do build ou 'lastBuild'"}
    },
    "required": ["job_path", "build_number"]
}

JENKINS_LIST_SHARED_LIBRARIES = {
    "type": "object",
    "description": "Lista as Jenkins Global Shared Libraries configuradas via script Groovy no /scriptText.",
    "properties": {}
}

JENKINS_BUILD_JOB = {
    "type": "object",
    "description": "Dispara o build de um job via CLI, opcionalmente com parâmetros.",
    "properties": {
        "job_name": {"type": "string", "description": "Nome do job"},
        "parameters": {"type": "object", "description": "Dicionário de parâmetros key=value"}
    },
    "required": ["job_name"]
}

JENKINS_NODE_LIFECYCLE = {
    "type": "object",
    "description": "Gerencia o ciclo de vida de um node (connect, disconnect, online, offline) via CLI.",
    "properties": {
        "node_name": {"type": "string", "description": "Nome do agente"},
        "action": {"type": "string", "enum": ["connect", "disconnect", "online", "offline"], "description": "Ação a realizar"},
        "message": {"type": "string", "description": "Mensagem/motivo da alteração"}
    },
    "required": ["node_name", "action"]
}

JENKINS_LIST_PLUGINS = {
    "type": "object",
    "description": "Lista todos os plugins instalados no Jenkins e suas versões.",
    "properties": {}
}

JENKINS_VIEW_OPS = {
    "type": "object",
    "description": "Lista ou remove Views (visões) do Jenkins.",
    "properties": {
        "action": {"type": "string", "enum": ["list", "delete"], "description": "Ação a realizar"},
        "view_name": {"type": "string", "description": "Nome da view (obrigatório para delete)"}
    },
    "required": ["action"]
}
