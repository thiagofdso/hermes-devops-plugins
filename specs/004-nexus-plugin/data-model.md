# Data Model: Nexus Plugin

## Entities

### Repository
Represents a Nexus repository.
- `name` (string): Unique identifier for the repository.
- `format` (string): Format of the repository (e.g., `maven2`, `npm`, `raw`).
- `type` (string): Type of repository (`hosted`, `proxy`, `group`).
- `url` (string): Base URL for the repository.

### Component
Represents a logical package.
- `id` (string): Unique identifier for the component.
- `repository` (string): Repository where the component is located.
- `group` (string): Group identifier (e.g., Maven `groupId`).
- `name` (string): Name of the component.
- `version` (string): Version of the component.
- `format` (string): Component format.
- `assets` (array): List of associated assets.

### Asset
Represents a physical file.
- `id` (string): Unique identifier for the asset.
- `path` (string): Path within the repository.
- `downloadUrl` (string): Direct link to the file.
- `checksum` (object): Map of checksums (md5, sha1, etc.).
- `fileSize` (integer): Size of the file in bytes.
- `lastModified` (datetime): Last modified timestamp.
- `uploader` (string): User who uploaded the asset.
