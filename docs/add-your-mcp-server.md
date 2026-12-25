# How do I add my MCP server to this list?

Copy the template from [AGENTS.md](../AGENTS.md) to `entries/<owner>-<repo>.toml`, fill it in and open a pull request to `develop`.

| Field | What to write |
| --- | --- |
| `name` | The server's name for people, such as "Email Integration" |
| `repo` | The GitHub repository root |
| `path` | Only in a monorepo: the server's folder, such as `src/git` |
| `registry_type` | Where the package is: `npm`, `pypi`, `nuget`, `cargo`, `oci`, `mcpb` or `none` |
| `package` | Its exact name there; `""` when the type is `none` |
| `transport` | `stdio`, or `streamable-http` when it only runs as a local web server |
| `registry_name` | Its name in the official MCP registry, or `""` |
| `language` | The language the server is written in |
| `category` | An id from `data/categories.toml` |
| `official` | `true` only when the repository belongs to the vendor of the service |
| `blurb` | One sentence that says what the server does |

## Get into the official MCP registry

It is optional here, but it shows that you own the package. In short:

1. Add the name to your package. For npm, set `"mcpName": "io.github.<owner>/<server>"` in `package.json`. For PyPI, put `<!-- mcp-name: io.github.<owner>/<server> -->` in the README. Publish that version.
2. Write a `server.json` with the same name.
3. Publish it with the registry's `mcp-publisher` command line tool.

The [registry docs](https://github.com/modelcontextprotocol/registry/tree/main/docs) have the details. Then set `registry_name` in your entry.
