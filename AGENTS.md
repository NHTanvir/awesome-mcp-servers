# Submitting an MCP server (for AI agents and people)

1. Search `servers.json` for your repository and package.
2. Fork the repo and branch from `develop`.
3. Add one file, `entries/<owner>-<repo>.toml`, in lowercase with hyphens. In a monorepo use `entries/<owner>-<repo>-<package>.toml`.
4. Fill in the template from the server's own repository. Touch no other file.
5. Run `python scripts/validate.py entries/<slug>.toml` and `python scripts/check_entry.py entries/<slug>.toml` (Python 3.11+, no installs needed).
6. Open a PR to `develop` titled `Add <server name>`. One server per PR.

No fork? Use the "Add a server" issue form.

## Template

```toml
name = "Email Integration"
repo = "https://github.com/username/email-integration-mcp"
path = "src/email"            # delete this line unless the server is in a folder of a monorepo
registry_type = "npm"         # npm | pypi | nuget | cargo | oci | mcpb | none
package = "@username/email-integration-mcp"   # "" when registry_type = "none"
transport = "stdio"           # stdio | streamable-http
registry_name = "io.github.username/email-integration-mcp"   # "" if it is not in the MCP registry
language = "typescript"
category = "work"             # an id from data/categories.toml
official = false              # true: the repo belongs to the vendor of the wrapped service
blurb = "Sends email and manages mail accounts."   # at most 140 characters
maintainer = false            # true only for the maintainer of this list
```

`language` values: `typescript`, `javascript`, `python`, `go`, `rust`, `csharp`, `java`, `kotlin`, `ruby`, `php`, `swift`, `other`.

For an `oci` package, write the full image name, such as `docker.io/owner/server` or `ghcr.io/owner/server`.

## What CI checks

- One file under `entries/` changed. `README.md`, `servers.json`, `data/health.json`, `docs/categories/` and `docs/servers-in-the-mcp-registry.md` are generated.
- Fields and values, the file name, and no second entry for the same package or repository.
- Live: the repository exists, is not archived and has a license; the package exists; the registry record is active and belongs to that package. A network error is a warning, not a failure.

## Common rejections

- A generated file was changed -> drop that change; add only the entry file.
- The file name does not match the repository, or the PR holds two entries -> rename; one server per PR.
- The repository and package are listed already -> edit that file instead.
- The package was not found -> publish it, or set `registry_type = "none"` and `package = ""`.
- `registry_name` was not found, is not active, or differs from the name in the package -> publish to the registry first, or set `registry_name = ""`.
- A hosted endpoint without a source repository -> submit it to awesome-remote-mcp-servers.
- A client, gateway, framework, skill or tutorial -> this list holds servers only.
