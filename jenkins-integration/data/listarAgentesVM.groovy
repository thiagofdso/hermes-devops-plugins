import jenkins.model.Jenkins
import hudson.model.Node

def j = Jenkins.instance
def labelsToNodes = [:].withDefault { [] }

j.nodes.each { Node node ->
    def nodeName = node.getNodeName()
    def labelString = node.getLabelString() ?: ''

    if (labelString.trim()) {
        labelString.split(/\s+/).each { String label ->
            if (label) {
                labelsToNodes[label] << nodeName
            }
        }
    } else {
        labelsToNodes['no-label'] << nodeName
    }
}

labelsToNodes.each { label, nodes ->
    println "LABEL: ${label} -> AGENTS: [${nodes.join(', ')}]"
}
