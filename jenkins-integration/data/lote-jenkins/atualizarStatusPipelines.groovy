import jenkins.model.*
import jenkins.branch.OrganizationFolder
import org.jenkinsci.plugins.workflow.multibranch.WorkflowMultiBranchProject
import com.cloudbees.hudson.plugins.folder.Folder
import hudson.model.Job

// Configurações - Edite conforme necessário
def config = [
    folderRaiz: 'produto-ci',
    status: 'disabled' // Use 'disabled' para desabilitar ou 'enabled' para habilitar os Multibranch Pipelines
]

// Função principal recursiva para atualizar status dos Multibranch Pipelines
void atualizarStatusRecursivo(Folder folder, Map config) {
    folder.getItems().each { item ->
        if (item instanceof Folder) {
            atualizarStatusRecursivo(item, config)
        }
        else if (item instanceof OrganizationFolder) {
            item.getItems().each { subitem ->
                if (subitem instanceof WorkflowMultiBranchProject) {
                    atualizarStatusMultibranch(subitem, config)
                }
            }
        }
        else if (item instanceof WorkflowMultiBranchProject) {
            atualizarStatusMultibranch(item, config)
        }
        // Não faz nada para outros tipos de jobs
    }
}

// Atualiza status de um Multibranch Pipeline
void atualizarStatusMultibranch(WorkflowMultiBranchProject mbp, Map config) {
    boolean shouldDisable = (config.status == 'disabled')
    if (mbp.isDisabled() != shouldDisable) {
        mbp.setDisabled(shouldDisable)
        mbp.save()
        println "[SUCESSO] Multibranch Pipeline ${shouldDisable ? 'desabilitado' : 'habilitado'}: ${mbp.fullName}"
    } else {
        println "[INFO] Multibranch Pipeline já estava ${shouldDisable ? 'desabilitado' : 'habilitado'}: ${mbp.fullName}"
    }
}

// Execução
Folder folderRaiz = Jenkins.instance.getItemByFullName(config.folderRaiz)
if (folderRaiz) {
    atualizarStatusRecursivo(folderRaiz, config)
    println "Operação concluída. Verifique os logs acima."
} else {
    println "[ERRO] Pasta '${config.folderRaiz}' não encontrada!"
}