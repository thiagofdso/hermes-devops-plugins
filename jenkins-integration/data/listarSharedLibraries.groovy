import groovy.json.JsonOutput
import org.jenkinsci.plugins.workflow.libs.GlobalLibraries

def libraries = GlobalLibraries.get().getLibraries().collect { lib ->
    def retriever = lib.getRetriever()
    def retrieverInfo = [
        type: retriever?.class?.name
    ]

    if (retriever?.hasProperty('scm')) {
        def scm = retriever.scm
        retrieverInfo.scm = [
            type: scm?.class?.name
        ]

        if (scm?.hasProperty('remote')) {
            retrieverInfo.scm.remote = scm.remote
        }
        if (scm?.hasProperty('credentialsId')) {
            retrieverInfo.scm.credentialsId = scm.credentialsId
        }
        if (scm?.hasProperty('traits')) {
            retrieverInfo.scm.traits = scm.traits.collect { it.class.name }
        }
    }

    [
        name: lib.getName(),
        defaultVersion: lib.getDefaultVersion(),
        implicit: lib.isImplicit(),
        allowVersionOverride: lib.isAllowVersionOverride(),
        includeInChangesets: lib.isIncludeInChangesets(),
        retriever: retrieverInfo
    ]
}

println JsonOutput.prettyPrint(JsonOutput.toJson([
    count: libraries.size(),
    libraries: libraries
]))
