import jenkins.model.Jenkins
import hudson.model.Node
import hudson.slaves.CommandLauncher
import hudson.slaves.JNLPLauncher
import hudson.plugins.sshslaves.SSHLauncher

Jenkins.instance.nodes.each { Node node ->
    def nodeName = node.getNodeName()
    def launcher = node.getLauncher()

    String launcherType = "???"
    if (launcher == null) {
        launcherType = "(sem launcher)"
    } else if (launcher instanceof JNLPLauncher) {
        launcherType = "JNLP / Web Start (requer jnlp.jar / tunnel)"
    } else if (launcher instanceof CommandLauncher) {
        launcherType = "Launch agent via execution of command on the master (ex: command line)"
    } else if (launcher instanceof SSHLauncher) {
        launcherType = "SSH (SSHLauncher)"
    } else {
        launcherType = launcher.class.simpleName
    }

    println "AGENTE: ${nodeName}"
    println "  LAUNCHER: ${launcherType}"
    println "  LABELS: ${node.getLabelString() ?: ''}"
    println ""
}
