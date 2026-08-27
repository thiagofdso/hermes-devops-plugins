# Tool Contracts: Nexus Plugin

## nexus_list_repositories
List all repositories configured in Nexus.
- **Parameters**: None
- **Returns**: Array of Repository objects.

## nexus_get_repository
Get details for a specific repository.
- **Parameters**:
  - `repository_name` (string, required): Name of the repository.
- **Returns**: Repository object.

## nexus_list_components
List components in a specific repository.
- **Parameters**:
  - `repository` (string, required): Repository name.
  - `continuation_token` (string, optional): Token for pagination.
- **Returns**: List of Component objects and a continuation token.

## nexus_list_assets
List assets in a specific repository.
- **Parameters**:
  - `repository` (string, required): Repository name.
  - `continuation_token` (string, optional): Token for pagination.
- **Returns**: List of Asset objects and a continuation token.

## nexus_search_components
Search for components using various filters.
- **Parameters**:
  - `repository` (string, optional): Repository name.
  - `format` (string, optional): Component format (maven2, npm, etc.).
  - `group` (string, optional): Group ID or namespace.
  - `name` (string, optional): Component name.
  - `version` (string, optional): Component version.
  - `md5` (string, optional): MD5 hash.
  - `sha1` (string, optional): SHA-1 hash.
- **Returns**: List of matching Component objects.

## nexus_search_assets
Search for assets using various filters.
- **Parameters**:
  - `repository` (string, optional): Repository name.
  - `format` (string, optional): Asset format.
  - `group` (string, optional): Group ID.
  - `name` (string, optional): Name.
  - `version` (string, optional): Version.
- **Returns**: List of matching Asset objects with download URLs.
