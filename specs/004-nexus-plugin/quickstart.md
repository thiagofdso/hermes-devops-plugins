# Quickstart: Nexus Plugin

## Configuration
Set the following environment variables:
- `NEXUS_URL`: Base URL of your Nexus instance (e.g., `http://nexus.banpara.com:8081`).
- `NEXUS_USER`: Your Nexus username.
- `NEXUS_PASSWORD`: Your Nexus password.

## Example Prompts

### Repository Management
- "Liste os repositórios cadastrados no Nexus."
- "Quais são os repositórios do formato maven2?"

### Dependency Verification
- "Verifique se o componente 'multiservweb-back-end' versão '1.6.0' existe no repositório 'maven-releases'."
- "Busque assets do grupo 'br.b.banpara.multiserv' no Nexus."

### Artifact Validation
- "Confirme se o arquivo 'multiservweb-front-end-1.4.0.zip' está disponível para download."
- "Mostre o MD5 e a URL de download do jar 'api-msweb' versão '1.6.0'."
