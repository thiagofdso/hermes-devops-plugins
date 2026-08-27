# Specification: Nexus Plugin

**Short Name**: nexus-plugin
**Status**: Draft
**Owner**: [Project Owner]
**Created**: 2026-05-18

## 1. Overview
The Nexus Plugin enables Hermes to interact with a Sonatype Nexus Repository Manager. This integration allows users to manage repositories, verify dependencies, and validate artifact uploads/downloads (Maven, NPM, etc.) directly through Hermes tools and skills.

## 2. User Scenarios

### Scenario 1: Repository Management
**User**: DevOps Engineer
**Goal**: List and verify registered repositories.
**Flow**:
1. The user asks Hermes to list all configured repositories in Nexus.
2. Hermes calls the `/v1/repositories` endpoint.
3. Hermes returns a formatted list of repositories including their name, type (hosted/proxy/group), and format (maven/npm/raw/etc.).

### Scenario 2: Dependency Verification
**User**: Developer
**Goal**: Check if a specific component/dependency exists in a repository.
**Flow**:
1. The user provides a component name or GAV (GroupId, ArtifactId, Version) and a repository name.
2. Hermes uses the `/v1/components` or `/v1/search` (via assets/components) endpoints to locate the item.
3. Hermes confirms if the dependency exists and provides its details (size, upload date, download URL).

### Scenario 3: Artifact Upload Validation
**User**: CI/CD Pipeline / Release Manager
**Goal**: Confirm that a recent artifact upload was successful.
**Flow**:
1. After a build process, the user asks Hermes to verify if the artifact `my-app-1.6.0.jar` is available in the `maven-releases` repository.
2. Hermes searches for the component in the specified repository.
3. Hermes returns the metadata of the uploaded artifact, confirming its presence and integrity.

## 3. Functional Requirements

### FR1: Authentication and Configuration
- Use environment variables: `NEXUS_URL`, `NEXUS_USER`, and `NEXUS_PASSWORD`.
- Support connection to Nexus instances without TLS validation (insecure mode).
- Standardize the base client for all Nexus API calls.

### FR2: Repository Operations
- Retrieve a list of all registered repositories (`GET /v1/repositories`).
- Retrieve details for a specific repository (`GET /v1/repositories/{repositoryName}`).

### FR3: Component and Asset Discovery
- List components within a repository (`GET /v1/components`).
- Retrieve details for a specific component (`GET /v1/components/{id}`).
- List assets (individual files) associated with components (`GET /v1/assets`).
- Search for components based on criteria (e.g., repository, format, name, version).

### FR4: Artifact Information
- Provide the direct download URL for assets.
- Display metadata for assets (checksums, file size, last modified).

## 4. Success Criteria

| ID | Criterion | Measurement |
|----|-----------|-------------|
| SC1 | Repository Listing | Hermes returns the full list of Nexus repositories in under 2 seconds. |
| SC2 | Component Verification | Hermes accurately identifies the existence of an artifact by name and version. |
| SC3 | Secure/Insecure Access | Plugin successfully connects to Nexus with and without TLS validation enabled. |
| SC4 | Information Completeness | Tool output includes download URLs and checksums for verified artifacts. |

## 5. Key Entities
- **Repository**: A container for artifacts (Hosted, Proxy, or Group).
- **Component**: A logical package (e.g., a GAV in Maven).
- **Asset**: A physical file associated with a component (e.g., .jar, .pom, .zip).

## 6. Assumptions and Constraints
- **Assumptions**:
  - The Nexus API version is v1.
  - The user has appropriate permissions in Nexus to read repositories and components.
- **Constraints**:
  - Implementation must skip TLS validation as per user requirement.
  - Must use the specialized Hermes plugin skill for development.

## 7. Clarifications Needed
[NONE]
