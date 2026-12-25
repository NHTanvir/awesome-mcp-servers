"""Look an entry up on GitHub, in its package index and in the official MCP registry.

Usage: python scripts/check_entry.py entries/<slug>.toml ...
Exit codes: 0 passed (warnings are printed), 1 a definite problem.
Nothing is installed or run. Set GITHUB_TOKEN for the API limit.
"""

from __future__ import annotations

import json
import os
import re
import sys
import urllib.error
import urllib.request
from collections.abc import Callable
from datetime import UTC, date, datetime, timedelta
from pathlib import Path
from threading import BoundedSemaphore
from urllib.parse import quote

from common import Json, github_repo, read_entry

GITHUB = "https://api.github.com/repos"
MCP_REGISTRY = "https://registry.modelcontextprotocol.io/v0.1/servers"
META_KEY = "io.modelcontextprotocol.registry/official"
USER_AGENT = "awesome-mcp-servers-check/0.1 (weekly link check)"
NO_ANSWER = 0
CONNECTIONS = 16
STALE_AFTER = timedelta(days=365)
MARKER = re.compile(r"mcp-name:\s*([A-Za-z0-9._-]+/[A-Za-z0-9._-]+)")
Fetch = Callable[[str], tuple[int, str]]


class RateLimitedError(Exception):
    """GitHub refused more requests; no verdict can be given."""


class NoAnswerError(Exception):
    """A timeout, connection error or 5xx; no verdict can be given."""


def http_fetch(url: str) -> tuple[int, str]:
    """HTTP status and body; NO_ANSWER for a timeout or connection error."""
    headers = {"User-Agent": USER_AGENT}
    is_github = url.startswith(f"{GITHUB}/")
    token = os.environ.get("GITHUB_TOKEN")
    if token and is_github:
        headers["Authorization"] = f"Bearer {token}"
    method = "HEAD" if url.endswith(".mcpb") else "GET"
    try:
        with urllib.request.urlopen(
            urllib.request.Request(url, headers=headers, method=method), timeout=25
        ) as response:
            return response.status, response.read().decode("utf-8", errors="replace")
    except urllib.error.HTTPError as exc:
        limited = exc.headers.get("X-RateLimit-Remaining") == "0" or exc.headers.get("Retry-After")
        if is_github and (exc.code == 429 or (exc.code == 403 and limited)):
            raise RateLimitedError(url) from exc
        return exc.code, ""
    except (urllib.error.URLError, TimeoutError, ConnectionError):
        return NO_ANSWER, ""


class Lookup:
    """Fetches each address once per run."""

    def __init__(self, fetch: Fetch = http_fetch) -> None:
        self._fetch = fetch
        self._seen: dict[str, tuple[int, str]] = {}
        self._slots = BoundedSemaphore(CONNECTIONS)

    def get(self, url: str, missing: tuple[int, ...] = (404, 410)) -> str | None:
        """The body, or None when the server says there is nothing at this address."""
        if url not in self._seen:
            with self._slots:
                self._seen[url] = self._fetch(url)
        status, body = self._seen[url]
        if status == 200:
            return body
        if status in missing:
            return None
        raise NoAnswerError(f"no answer from {url} (HTTP {status or 'timeout'})")


def package_url(kind: str, package: str) -> tuple[str, tuple[int, ...]]:
    """(address that answers 200 when the package exists, statuses that mean it does not)."""
    if kind == "oci":
        name = re.sub(r"(@sha256:\w+|:[\w.-]+)$", "", package)
        host, _, path = name.partition("/")
        if host == "ghcr.io":
            scope = f"service=ghcr.io&scope=repository:{path}:pull"
            return f"https://ghcr.io/token?{scope}", (401, 403, 404)
        path = path if host == "docker.io" else name
        return f"https://hub.docker.com/v2/repositories/{path}/", (404,)
    urls = {
        "npm": f"https://registry.npmjs.org/{quote(package, safe='@/')}/latest",
        "pypi": f"https://pypi.org/pypi/{quote(package)}/json",
        "nuget": f"https://api.nuget.org/v3-flatcontainer/{quote(package.lower())}/index.json",
        "cargo": f"https://crates.io/api/v1/crates/{quote(package)}",
        "mcpb": package,
    }
    return urls[kind], (404, 410)


def _declared_name(kind: str, body: str) -> str:
    """The registry name inside an npm or PyPI package; "" when it has none."""
    data = json.loads(body)
    if kind == "npm":
        return str(data.get("mcpName") or "")
    match = MARKER.search(str(data["info"].get("description") or ""))
    return match.group(1) if match else ""


def check_repo(entry: Json, lookup: Lookup, today: date) -> tuple[list[str], Json]:
    repo = github_repo(entry["repo"])
    body = lookup.get(f"{GITHUB}/{repo}")
    if body is None:
        return [f"repository {repo} not found"], {}
    data = json.loads(body)
    facts: Json = {
        "license": (data.get("license") or {}).get("spdx_id"),
        "pushed_at": data["pushed_at"],
    }
    problems = []
    if data["full_name"].lower() != str(repo).lower():
        facts["moved_to"] = f"https://github.com/{data['full_name']}"
    if data.get("archived"):
        problems.append("the repository is archived")
    if facts["license"] is None:
        problems.append("GitHub finds no license in the repository")
    path = entry.get("path", "")
    if path and lookup.get(f"{GITHUB}/{data['full_name']}/contents/{quote(path)}") is None:
        problems.append(f"the repository has no folder '{path}'")
    pushed = datetime.fromisoformat(str(data["pushed_at"]).replace("Z", "+00:00")).date()
    facts["stale"] = today - pushed > STALE_AFTER
    return problems, facts


def check_package(entry: Json, lookup: Lookup) -> tuple[list[str], Json]:
    kind, package, name = entry["registry_type"], entry["package"], entry["registry_name"]
    if kind == "none":
        return [], {}
    url, missing = package_url(kind, package)
    body = lookup.get(url, missing)
    if body is None:
        return [f"{kind} has no package '{package}'"], {}
    if kind not in ("npm", "pypi"):
        return [], {}
    declared = _declared_name(kind, body)
    if name and declared and declared != name:
        return [f"the {kind} package says its registry name is '{declared}', not '{name}'"], {}
    if name and not declared and kind == "npm":
        return [f"the npm package has no mcpName; the entry says '{name}'"], {}
    return [], {"unlisted_name": declared} if declared and not name else {}


def check_registry(entry: Json, lookup: Lookup) -> tuple[list[str], Json]:
    name = entry["registry_name"]
    if not name:
        return [], {}
    body = lookup.get(f"{MCP_REGISTRY}/{quote(name, safe='')}/versions/latest")
    if body is None:
        return [f"the MCP registry has no server '{name}'"], {}
    try:
        record = json.loads(body)
        status = record["_meta"][META_KEY]["status"]
        packages = [p["identifier"] for p in record["server"].get("packages") or []]
    except (ValueError, KeyError, TypeError) as exc:
        raise NoAnswerError("the MCP registry answered in an unknown shape") from exc
    if status != "active":
        return [f"'{name}' is {status} in the MCP registry, not active"], {}
    package = entry["package"]
    if package and packages and not any(_same_package(package, p) for p in packages):
        return [f"the MCP registry lists {', '.join(packages)} for '{name}', not {package}"], {}
    return [], {"in_registry": True}


def _same_package(mine: str, theirs: str) -> bool:
    """Image tags and case do not matter."""
    return theirs.lower().split(":")[0] == mine.lower().split(":")[0] or mine == theirs


def check(entry: Json, lookup: Lookup, today: date) -> tuple[list[str], list[str], Json]:
    """(problems, warnings, facts). Only definite answers become problems."""
    problems: list[str] = []
    warnings: list[str] = []
    facts: Json = {}
    checks: tuple[Callable[[], tuple[list[str], Json]], ...] = (
        lambda: check_repo(entry, lookup, today),
        lambda: check_package(entry, lookup),
        lambda: check_registry(entry, lookup),
    )
    for run in checks:
        try:
            found, more = run()
        except NoAnswerError as exc:
            warnings.append(str(exc))
            continue
        problems += found
        facts |= more
    return problems, warnings, facts


def main(argv: list[str], fetch: Fetch = http_fetch) -> int:
    lookup = Lookup(fetch)
    actions = os.environ.get("GITHUB_ACTIONS") == "true"
    failed = False
    for arg in argv:
        entry, error = read_entry(Path(arg))
        problems: list[str] = [str(error)]
        warnings: list[str] = []
        if entry is not None:
            try:
                problems, warnings, facts = check(entry, lookup, datetime.now(UTC).date())
            except RateLimitedError:
                problems, facts, warnings = [], {}, ["GitHub's rate limit is used up; not checked"]
            if facts.get("stale"):
                warnings.append("no push to the repository for 12 months")
            if "unlisted_name" in facts:
                warnings.append(f"the package names '{facts['unlisted_name']}'; set registry_name")
        failed = failed or bool(problems)
        for level, messages in (("error", problems), ("warning", warnings)):
            for message in messages:
                print(f"::{level}::{message}" if actions else f"{level}: {arg}: {message}")
        if not problems and not warnings:
            print(f"{arg}: repository, package and registry record found")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
