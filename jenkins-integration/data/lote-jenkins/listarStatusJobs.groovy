import jenkins.model.*
import jenkins.branch.OrganizationFolder
import org.jenkinsci.plugins.workflow.multibranch.WorkflowMultiBranchProject
import com.cloudbees.hudson.plugins.folder.Folder
import hudson.model.Job
import hudson.model.AbstractProject
import org.jenkinsci.plugins.workflow.job.WorkflowJob

// Configurações - Edite conforme necessário
def config = [
    folderRaiz: 'produto-cd'
]

// Função principal recursiva para listar status dos jobs
void listarJobsRecursivo(Folder folder, String prefixo = "") {
    folder.getItems().each { item ->
        if (item instanceof Folder) {
            println "[PASTA] ${prefixo}${item.name}/"
            listarJobsRecursivo(item, prefixo + item.name + "/")
        }
        else if (item instanceof OrganizationFolder) {
            def orgStatus = obterStatusJob(item)
            println "[ORGANIZATION FOLDER] ${prefixo}${item.name}/ - Status: ${orgStatus}"
            item.getItems().each { subitem ->
                listarStatusJob(subitem, prefixo + item.name + "/")
            }
        }
        else if (item instanceof Job) {
            listarStatusJob(item, prefixo)
        }
    }
}

// ✅ FUNÇÃO CORRIGIDA - Verifica status do job de forma segura
String obterStatusJob(def job) {
    try {
        // Usa isBuildable() que é mais confiável que isDisabled()
        if (job.respondsTo('isBuildable')) {
            return job.isBuildable() ? 'HABILITADO' : 'DESABILITADO'
        }
        // Fallback para jobs que têm isDisabled()
        else if (job.respondsTo('isDisabled')) {
            return job.isDisabled() ? 'DESABILITADO' : 'HABILITADO'
        }
        // Para OrganizationFolders e outros tipos
        else if (job.hasProperty('disabled')) {
            return job.disabled ? 'DESABILITADO' : 'HABILITADO'
        }
        else {
            return 'INDETERMINADO'
        }
    } catch (Exception e) {
        return "ERRO: ${e.message}"
    }
}

// ✅ FUNÇÃO CORRIGIDA - Verifica fila de forma segura
String obterStatusFila(def job) {
    try {
        if (job.respondsTo('isInQueue') && job.isInQueue()) {
            // Acesso seguro ao item da fila
            def queue = Jenkins.instance.queue
            def queueItem = queue.items.find { it.task == job }
            return queueItem ? "SIM (${queueItem.id})" : 'SIM'
        }
        return 'NÃO'
    } catch (Exception e) {
        return 'N/A'
    }
}

// Lista informações detalhadas de um job específico
void listarStatusJob(Job job, String prefixo = "") {
    def tipoJob = obterTipoJob(job)
    def statusHabilitado = obterStatusJob(job)  // ✅ CORRIGIDO
    def ultimoBuild = job.lastBuild?.number ?: 'Nenhum'
    def ultimoResultado = job.lastBuild?.result?.toString() ?: 'N/A'
    def ultimoSucesso = job.lastSuccessfulBuild?.number ?: 'Nenhum'
    
    // ✅ CORRIGIDO - Verificação segura de construção
    def construindo = 'NÃO'
    try {
        if (job.respondsTo('isBuilding')) {
            construindo = job.isBuilding() ? 'SIM' : 'NÃO'
        }
    } catch (Exception e) {
        construindo = 'N/A'
    }
    
    def numeroFilas = obterStatusFila(job)  // ✅ CORRIGIDO
    
    println """
[JOB] ${prefixo}${job.name}
    Tipo: ${tipoJob}
    Status: ${statusHabilitado}
    Construindo: ${construindo}
    Na fila: ${numeroFilas}
    Último build: #${ultimoBuild}
    Último resultado: ${ultimoResultado}
    Último sucesso: #${ultimoSucesso}
    URL: ${job.absoluteUrl}
    Descrição: ${job.description ?: 'N/A'}
    ────────────────────────────────────────────────────────────"""
}

// Determina o tipo específico do job
String obterTipoJob(Job job) {
    if (job instanceof WorkflowMultiBranchProject) {
        return "Multibranch Pipeline"
    } else if (job instanceof WorkflowJob) {
        return "Pipeline"
    } else if (job instanceof hudson.model.FreeStyleProject) {
        return "Freestyle Project"
    } else if (job instanceof hudson.maven.MavenModuleSet) {
        return "Maven Project"
    } else if (job instanceof hudson.matrix.MatrixProject) {
        return "Multi-configuration Project"
    } else {
        return job.getClass().getSimpleName()
    }
}

// ✅ FUNÇÃO CORRIGIDA - Estatísticas com tratamento de erro
void obterEstatisticas(Folder folder) {
    def contadores = [
        total: 0,
        habilitados: 0,
        desabilitados: 0,
        construindo: 0,
        naFila: 0,
        tipos: [:]
    ]
    
    contarJobsRecursivo(folder, contadores)
    
    println """
════════════════════════════════════════════════════════════
                    ESTATÍSTICAS GERAIS
════════════════════════════════════════════════════════════
Total de jobs: ${contadores.total}
Jobs habilitados: ${contadores.habilitados}
Jobs desabilitados: ${contadores.desabilitados}
Jobs construindo: ${contadores.construindo}
Jobs na fila: ${contadores.naFila}

DISTRIBUIÇÃO POR TIPO:"""
    
    contadores.tipos.each { tipo, quantidade ->
        println "  ${tipo}: ${quantidade}"
    }
    println "════════════════════════════════════════════════════════════"
}

// ✅ FUNÇÃO CORRIGIDA - Contagem com tratamento de erro
void contarJobsRecursivo(Folder folder, Map contadores) {
    folder.getItems().each { item ->
        if (item instanceof Folder) {
            contarJobsRecursivo(item, contadores)
        }
        else if (item instanceof OrganizationFolder) {
            item.getItems().each { subitem ->
                if (subitem instanceof Job) {
                    contabilizarJob(subitem, contadores)
                }
            }
        }
        else if (item instanceof Job) {
            contabilizarJob(item, contadores)
        }
    }
}

// ✅ FUNÇÃO CORRIGIDA - Contabilização segura
void contabilizarJob(Job job, Map contadores) {
    contadores.total++
    
    def status = obterStatusJob(job)
    if (status == 'HABILITADO') {
        contadores.habilitados++
    } else if (status == 'DESABILITADO') {
        contadores.desabilitados++
    }
    
    // Verificação segura de construção
    try {
        if (job.respondsTo('isBuilding') && job.isBuilding()) {
            contadores.construindo++
        }
    } catch (Exception e) {
        // Ignora erros de acesso
    }
    
    // Verificação segura da fila
    try {
        if (job.respondsTo('isInQueue') && job.isInQueue()) {
            contadores.naFila++
        }
    } catch (Exception e) {
        // Ignora erros de acesso
    }
    
    def tipo = obterTipoJob(job)
    contadores.tipos[tipo] = (contadores.tipos[tipo] ?: 0) + 1
}

// ════════════════════════════════════════════════════════════
//                        EXECUÇÃO
// ════════════════════════════════════════════════════════════

println """
════════════════════════════════════════════════════════════
           LISTAGEM DE STATUS DOS JOBS JENKINS
           Pasta raiz: ${config.folderRaiz}
════════════════════════════════════════════════════════════"""

Folder folderRaiz = Jenkins.instance.getItemByFullName(config.folderRaiz)

if (folderRaiz) {
    obterEstatisticas(folderRaiz)
    
    println "\n════════════════════════════════════════════════════════════"
    println "                    DETALHES DOS JOBS"
    println "════════════════════════════════════════════════════════════"
    
    listarJobsRecursivo(folderRaiz)
    
    println "\n════════════════════════════════════════════════════════════"
    println "                LISTAGEM CONCLUÍDA"
    println "════════════════════════════════════════════════════════════"
    
} else {
    println "[ERRO] Pasta '${config.folderRaiz}' não encontrada!"
    println "\nPastas disponíveis na raiz:"
    Jenkins.instance.getItems(Folder.class).each { folder ->
        println "  - ${folder.name}"
    }
}
