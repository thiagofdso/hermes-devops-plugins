# Research: Nexus Plugin

## Nexus API Analysis

### Endpoints
- **Repositories**: `GET /v1/repositories`
  - Returns a list of all repositories.
  - Useful for SC1 (Repository Listing).
- **Components**: `GET /v1/components`
  - Requires `repository` query parameter.
  - Returns a list of components with pagination support via `continuationToken`.
- **Assets**: `GET /v1/assets`
  - Requires `repository` query parameter.
  - Returns individual files (assets) within a repository.
  - Useful for verifying specific files like `.jar`, `.zip`.
- **Search**: `GET /v1/search`
  - Highly flexible search for components across repositories.
  - Supports format-specific parameters (e.g., `maven.groupId`, `maven.artifactId`, `npm.scope`).
  - Essential for SC2 (Component Verification) and SC4 (Information Completeness).

### Authentication
- Nexus uses HTTP Basic Authentication.
- Provided variables: `NEXUS_USER`, `NEXUS_PASSWORD`.

### Technical Decisions
- **HTTP Client**: Use `requests` for consistency with `jenkins-integration` and `gitlab-integration`.
- **TLS Validation**: Disable TLS validation as requested by the user (`verify=False`).
- **Data Filtering**: Hermes tools should filter the large JSON responses from Nexus to include only essential fields (name, version, downloadUrl, checksums) to save context tokens.

### Patterns to Follow
- `NexusClient` class in `client.py` following `GitLabClient` pattern.
- Tool handlers in `tools.py` returning JSON strings.
- Paged results handling for components and assets.

## Unknowns Resolved
- **Response Structure**: Mapped `RepositoryXO`, `ComponentXO`, and `AssetXO` from `nexus.json`.
- **Search Capabilities**: Confirmed `/v1/search` supports Maven and NPM specific queries as per user examples.
