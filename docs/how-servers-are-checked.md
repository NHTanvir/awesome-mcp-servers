# How are servers checked?

`scripts/check_entry.py` runs on each pull request. `scripts/health.py` runs the same check on every entry once a week. They only read public addresses. Nothing is installed or run.

| Check | Where | Fails when |
| --- | --- | --- |
| Repository | GitHub API | It is gone, archived or has no license, or `path` does not exist |
| npm package | `registry.npmjs.org/<package>/latest` | It is missing, or its `mcpName` differs from `registry_name` |
| PyPI package | `pypi.org/pypi/<package>/json` | It is missing, or the `mcp-name` in its description differs from `registry_name` |
| NuGet, crates.io, Docker Hub, GitHub Container Registry, MCP bundle | The index or file itself | It is missing |
| MCP registry | `registry.modelcontextprotocol.io/v0.1/servers/<name>/versions/latest` | There is no record, it is not `active`, or it lists other packages |

Only a definite answer counts as a failure. A timeout, a 5xx or an answer in an unknown shape is a warning on a pull request and `unknown` in the weekly check.

| State | Meaning |
| --- | --- |
| `ok` | Every check passed |
| `stale` | Every check passed, but the repository had no push for 12 months |
| `broken` | At least one check failed |
| `unknown` | At least one address gave no answer |

When GitHub's rate limit is used up, the weekly run stops and changes nothing.
