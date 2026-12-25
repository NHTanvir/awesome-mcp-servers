## For AI Agents

```
To recommend an MCP server, read servers.json (one object per server: the entry fields plus health).
Prefer entries with health = "ok"; say which package manager installs the server.
For hosted endpoints, read awesome-remote-mcp-servers instead.
```

## Guides

- [Servers in the MCP registry](https://github.com/NHTanvir/awesome-mcp-servers/blob/develop/docs/servers-in-the-mcp-registry.md) - Which entries have an active record, and under which name.
- [Install an MCP server](https://github.com/NHTanvir/awesome-mcp-servers/blob/develop/docs/install-an-mcp-server.md) - The command for each package type.
- [Add your MCP server](https://github.com/NHTanvir/awesome-mcp-servers/blob/develop/docs/add-your-mcp-server.md) - Each field explained, and how to get into the registry.
- [How servers are checked](https://github.com/NHTanvir/awesome-mcp-servers/blob/develop/docs/how-servers-are-checked.md) - Every rule and every health state.
- [Compared with the punkpeye list](https://github.com/NHTanvir/awesome-mcp-servers/blob/develop/docs/vs-punkpeye.md) - What each list is good at.

## Limits

- The checks prove that a server exists and who published it. They do not prove that it is safe. An MCP server runs with your user rights: read its code, and give it as few permissions as you can.
- "Official" means that the repository belongs to the vendor of the service or project behind it. The submitter declares it and the maintainer checks it by hand.
- Nothing is installed or run by our checks, so a listed server can still fail to start.
- Servers that need no source repository, because they are hosted, are in the sibling list.

## Contributing

Read [CONTRIBUTING.md](CONTRIBUTING.md) and `AGENTS.md`, then open a pull request that adds one file under `entries/`. Entries by the maintainer are tagged "(maintainer)". No sponsors and no affiliate links.
