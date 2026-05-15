import jenkins.model.Jenkins
import hudson.model.Queue
import org.jenkinsci.plugins.workflow.support.steps.ExecutorStepExecution.PlaceholderTask

def fila = Jenkins.instance.queue

if (fila.items.size() == 0) {
    println "✅ Fila vazia. Nenhum job para cancelar."
} else {
    def itensCancelados = []
    def itemsCopy = fila.items.toList()
    
    itemsCopy.each { item ->
        try {
            def task = item.task
            def jobName = "[Nome não disponível]"
            
            // Tratamento para PlaceholderTask (Pipeline Steps)
            if (task instanceof PlaceholderTask) {
                jobName = "Pipeline Step (PlaceholderTask)"
            } 
            // Tratamento para jobs normais
            else {
                jobName = task.hasProperty('fullDisplayName') ? task.fullDisplayName : task.toString()
            }
            
            if (fila.cancel(item)) {
                itensCancelados.add("${item.id} | ${jobName}")
            }
        } catch (Exception e) {
            println "❌ Erro ao cancelar item ${item.id}: ${e.message}"
        }
    }
    
    // Relatório final
    println "═".multiply(50)
    println "Jobs cancelados (${itensCancelados.size()}):"
    itensCancelados.each { println "- $it" }
    println "═".multiply(50)
}
