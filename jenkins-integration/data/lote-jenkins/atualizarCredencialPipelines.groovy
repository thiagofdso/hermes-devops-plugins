import jenkins.model.*
import jenkins.branch.OrganizationFolder
import org.jenkinsci.plugins.workflow.multibranch.WorkflowMultiBranchProject
import com.cloudbees.hudson.plugins.folder.Folder
import org.jenkinsci.plugins.workflow.job.WorkflowJob

// Configurações - Edite conforme necessário
def config = [
    folderRaiz: 'sandbox',
    novoCredentialId: 'ldap.gen_jenkins.credenciais', // Substitua pelo ID real
    atualizarOrganizationFolders: true,
    atualizarMultibranchPipelines: true,
    atualizarPipelineJobs: true
]

// Função principal recursiva
void atualizarCredentials(Folder folder, Map config) {
    folder.getItems().each { item ->
        // Organization Folders
        if (config.atualizarOrganizationFolders && item instanceof OrganizationFolder) {
            atualizarOrganizationFolder(item, config.novoCredentialId)
        }
        // Multibranch Pipelines
        else if (config.atualizarMultibranchPipelines && item instanceof WorkflowMultiBranchProject) {
            atualizarMultibranch(item, config.novoCredentialId)
        }
        // Pipeline Jobs
        else if (config.atualizarPipelineJobs && item instanceof WorkflowJob) {
            atualizarPipelineJob(item, config.novoCredentialId)
        }
        // Subfolders
        else if (item instanceof Folder) {
            atualizarCredentials(item, config)
        }
    }
}

// Atualização de Organization Folder
void atualizarOrganizationFolder(OrganizationFolder folder, String credentialId) {
    folder.getNavigators().each { nav ->
        if (nav.hasProperty('credentialsId')) {
            nav.credentialsId = credentialId
            println "[SUCESSO] Organization Folder atualizada: ${folder.fullName}"
            folder.save()
        }
    }
}

// Atualização de Multibranch Pipeline
void atualizarMultibranch(WorkflowMultiBranchProject mbp, String credentialId) {
    mbp.getSources().each { branchSource ->
        // Acessa o SCMSource (GitHub, GitLab, etc.) dentro do BranchSource
        def scmSource = branchSource.getSource()
        
        // Verifica se o SCMSource possui a propriedade 'credentialsId'
        if (scmSource.metaClass.hasProperty(scmSource, 'credentialsId')) {
            if (scmSource.credentialsId != credentialId) {
                scmSource.credentialsId = credentialId
                println "[SUCESSO] Multibranch atualizado: ${mbp.fullName}"
                mbp.save()
            }
        } else {
            println "[AVISO] SCMSource de ${mbp.fullName} não possui 'credentialsId'."
        }
    }
}


// Atualização de Pipeline Jobs
void atualizarPipelineJob(WorkflowJob job, String credentialId) {
    // Acessa a definição do SCM configurada no job (quando usa "Pipeline script from SCM")
    def definition = job.getDefinition()
    if (definition instanceof org.jenkinsci.plugins.workflow.cps.CpsScmFlowDefinition) {
        def scm = definition.getScm()
        if (scm.hasProperty('userRemoteConfigs')) {
            scm.userRemoteConfigs.each { remoteConfig ->
                if (remoteConfig.credentialsId != credentialId) {
                    remoteConfig.credentialsId = credentialId
                    job.save()
                    println "[SUCESSO] Pipeline Job atualizado: ${job.fullName}"
                }
            }
        }
    } else {
        println "[AVISO] Job ${job.fullName} não usa SCM configurado pela UI."
    }
}


// Execução
Folder folderRaiz = Jenkins.instance.getItemByFullName(config.folderRaiz)
if (folderRaiz) {
    atualizarCredentials(folderRaiz, config)
    println "Operação concluída. Verifique os logs acima."
} else {
    println "[ERRO] Pasta '${config.folderRaiz}' não encontrada!"
}
