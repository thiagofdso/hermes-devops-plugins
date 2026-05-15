import jenkins.model.Jenkins
import org.csanchez.jenkins.plugins.kubernetes.KubernetesCloud
import org.csanchez.jenkins.plugins.kubernetes.PodTemplate

def jenkinsLabels = new HashSet()

Jenkins.instance.clouds.each { cloud ->
    if (cloud instanceof KubernetesCloud) {
        cloud.templates.each { PodTemplate pt ->
            if (pt.label) {
                jenkinsLabels.add(pt.label)
            }
        }
    }
}

println "Labels de Pod Templates (Jenkins):"
jenkinsLabels.sort().each { println "  - ${it}" }
