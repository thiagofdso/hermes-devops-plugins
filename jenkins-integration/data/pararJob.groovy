import jenkins.model.Jenkins
import hudson.model.Result

def jobName = "produto-ci/idevops/idevops-coleta-agendada"
def buildNum = 34

def job = Jenkins.instance.getItemByFullName(jobName)
def build = job?.getBuildByNumber(buildNum)

if (build != null && build.isBuilding()) {
    println "Abortando build ${jobName} #${buildNum}"
    build.finish(Result.ABORTED, new java.io.IOException("Aborting build via script console"))
} else {
    println "Build não encontrado ou já finalizado: ${jobName} #${buildNum}"
}
