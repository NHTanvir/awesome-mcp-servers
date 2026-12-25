# How do I install an MCP server from this list?

Most servers here talk over standard input and output (`stdio`): your AI client starts the program and closes it again. The client needs a command. Take it from the package type of the entry.

| Package type | Command | Needs |
| --- | --- | --- |
| npm | `npx -y <package>` | Node.js |
| PyPI | `uvx <package>` | [uv](https://docs.astral.sh/uv/) |
| Docker image | `docker run -i --rm <image>` | Docker |
| NuGet | `dnx <package>` | .NET 10 SDK |
| crates.io | `cargo install <package>`, then the program's name | Rust |
| Install from source | See the repository's README | |

Some servers need arguments, an API key or a different program name. Read the README before you add one.

In Claude Code:

```sh
claude mcp add filesystem -- npx -y @modelcontextprotocol/server-filesystem ~/projects
```

In a client with a JSON file:

```json
{
  "mcpServers": {
    "filesystem": {
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-filesystem", "/home/me/projects"]
    }
  }
}
```

## Before you add one

- Pin a version in shared setups, for example `npx -y @playwright/mcp@1.2.3`, so an update does not change what runs.
- Give database servers a read-only account.
- Keep API keys in the client's environment settings, not in a file you commit.
