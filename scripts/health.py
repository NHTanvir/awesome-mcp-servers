"""Check every entry against its repo, package and registry record. Writes data/health.json.

Usage: python scripts/health.py [--no-write] [--report PATH] [--now YYYY-MM-DD]
Exit codes: 0 nothing to report, 1 something to report, 3 rate limited (nothing written).
Set GITHUB_TOKEN: without it the GitHub API allows 60 requests an hour.
"""

from __future__ import annotations

import json
import sys
from concurrent.futures import ThreadPoolExecutor
from datetime import UTC, date, datetime
from pathlib import Path

from check_entry import CONNECTIONS, Fetch, Lookup, RateLimitedError, check, http_fetch
from common import ROOT, Json, load_entries


def state_of(problems: list[str], warnings: list[str], stale: bool) -> str:
    if problems:
        return "broken"
    if warnings:
        return "unknown"
    return "stale" if stale else "ok"


def check_all(entries: list[Json], fetch: Fetch, today: date) -> Json:
    lookup = Lookup(fetch)
    with ThreadPoolExecutor(CONNECTIONS) as pool:
        results = list(pool.map(lambda e: check(e, lookup, today), entries))
    health: Json = {}
    for entry, (problems, warnings, facts) in zip(entries, results, strict=True):
        info = {key: value for key, value in facts.items() if key != "stale"}
        info["state"] = state_of(problems, warnings, bool(facts.get("stale")))
        notes = problems + warnings
        if notes:
            info["note"] = "; ".join(notes)
        health[entry["slug"]] = info
    return {"checked": today.isoformat(), "entries": dict(sorted(health.items()))}


def report(health: Json) -> str:
    lines = []
    for slug, info in health["entries"].items():
        name = f"entries/{slug}.toml"
        if info["state"] == "stale":
            lines.append(f"- stale: {name} (no push since {info['pushed_at'][:10]})")
        elif info["state"] != "ok":
            lines.append(f"- {info['state']}: {name} ({info['note']})")
        if "moved_to" in info:
            lines.append(f'- moved: {name}, set repo = "{info["moved_to"]}"')
        if "unlisted_name" in info:
            lines.append(f'- new in the registry? {name}, registry_name "{info["unlisted_name"]}"')
    if not lines:
        return f"All entries are healthy (checked {health['checked']}).\n"
    return "\n".join([f"Server health, {health['checked']}:", "", *lines]) + "\n"


def main(argv: list[str], root: Path = ROOT, fetch: Fetch = http_fetch) -> int:
    def option(name: str) -> str | None:
        return argv[argv.index(name) + 1] if name in argv else None

    now = option("--now")
    today = date.fromisoformat(now) if now else datetime.now(UTC).date()
    try:
        health = check_all(load_entries(root), fetch, today)
    except RateLimitedError as exc:
        print(f"rate limited ({exc}); nothing was marked", file=sys.stderr)
        return 3
    if "--no-write" not in argv:
        path = root / "data" / "health.json"
        path.write_text(json.dumps(health, indent=2) + "\n", encoding="utf-8")
    text = report(health)
    print(text, end="")
    target = option("--report")
    if target:
        Path(target).write_text(text, encoding="utf-8")
    return 0 if text.startswith("All entries are healthy") else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
