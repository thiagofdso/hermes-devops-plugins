# Quickstart: SonarQube Hermes Plugin

## Prerequisites
- Python 3.10+
- A running SonarQube v25.8+ instance

## Configuration
Before running the plugin within the Hermes Agent, set the required environment variables:

```bash
export SONARQUBE_URL="http://localhost:9000"
export SONARQUBE_TOKEN="your_personal_access_token_here"
```

## Running the plugin
If running the Hermes Agent with this plugin enabled:

```bash
hermes-agent run
```

## Using the tools
In the Hermes interface, you can issue commands such as:
- "List all projects in SonarQube"
- "Get the quality metrics for project `my-app`"
- "Check the quality gate status of `my-app`"
- "Show me the top 10 bugs in `my-app`"
