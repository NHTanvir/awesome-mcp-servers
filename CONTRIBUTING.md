# Contributing

The steps and the template are in [AGENTS.md](AGENTS.md). This page is the selection policy.

## Selection criteria

- It is an MCP server that people run themselves, with its source in a public GitHub repository.
- The repository has code, a README and a license, and is not archived.
- The package and the registry name in the entry are real, and belong to that repository.
- The blurb says what the server does, in your own words.

Not accepted: hosted endpoints without source, clients, gateways, frameworks, skills, prompts and tutorials; the same package under a new name; marketing blurbs; shortener or directory links; a fourth open PR from one account with none merged.

We ask for no star, badge or link back, and we take no sponsors or paid placement.

## Review

- A correct one-file PR passes `pr.yml` and is merged within 48 hours, with a merge commit, never squashed.
- A red PR gets one comment with the fix and is closed after 7 days without an update.
- After the merge, `render.yml` rebuilds the generated files.
- A weekly job checks every entry and updates one "Server health" issue. The rules and states are in [docs/how-servers-are-checked.md](docs/how-servers-are-checked.md).

## Maintainer setup (once)

```sh
gh api -X PUT repos/NHTanvir/awesome-mcp-servers/actions/permissions/fork-pr-contributor-approval \
  -f approval_policy=first_time_contributors_new_to_github
gh repo edit NHTanvir/awesome-mcp-servers --add-topic awesome,awesome-list,mcp,mcp-server,mcp-servers,awesome-mcp,awesome-mcp-servers,model-context-protocol \
  --add-topic modelcontextprotocol,mcp-registry,mcp-tools,ai-agents,llm,ai-tools \
  --description "awesome-mcp-servers is a curated list of MCP servers, one file per server, checked weekly against its repo, npm or PyPI package and the official MCP registry"
```

The first command lets `pr.yml` run on most first-time contributors' PRs without a click. The second is needed because awesome-lint fails without a description and the topics `awesome` and `awesome-list`. Merge only when `pr.yml` is green. Do not make it a required check, because `render.yml` pushes the generated files straight to `develop`.

## Development

```sh
uv sync
uv run ruff check . && uv run mypy && uv run pytest
uv run python scripts/validate.py
GITHUB_TOKEN=$(gh auth token) uv run python scripts/health.py
uv run python scripts/render.py
```
