"""Shared loading helpers for validate.py, check_entry.py, pr_check.py, render.py and health.py."""

from __future__ import annotations

import json
import re
import tomllib
from pathlib import Path
from typing import Any
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parent.parent
PACKAGE_TYPES = ("npm", "pypi", "nuget", "cargo", "oci", "mcpb", "none")
TRANSPORTS = ("stdio", "streamable-http")
LANGUAGES = {
    "typescript": "TypeScript",
    "javascript": "JavaScript",
    "python": "Python",
    "go": "Go",
    "rust": "Rust",
    "csharp": "C#",
    "java": "Java",
    "kotlin": "Kotlin",
    "ruby": "Ruby",
    "php": "PHP",
    "swift": "Swift",
    "other": "Other",
}
REQUIRED = (
    "name",
    "repo",
    "registry_type",
    "package",
    "transport",
    "registry_name",
    "language",
    "category",
    "official",
    "blurb",
)
OPTIONAL = ("path", "maintainer")
GENERATED = ("README.md", "servers.json", "data/health.json", "docs/servers-in-the-mcp-registry.md")
GENERATED_DIRS = ("docs/categories/",)
SLUG = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")
GITHUB_REPO = re.compile(r"https://github\.com/([A-Za-z0-9-]+)/([A-Za-z0-9_.-]+)")
Json = dict[str, Any]


def is_generated(path: str) -> bool:
    return path in GENERATED or path.startswith(GENERATED_DIRS)


def slugify(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")


def github_repo(url: str) -> str | None:
    """owner/name of a GitHub repository root, else None."""
    match = GITHUB_REPO.fullmatch(url)
    if match is None or match.group(2).endswith(".git"):
        return None
    return f"{match.group(1)}/{match.group(2)}"


def normalize_url(url: str) -> str:
    """Key used to spot duplicates: no scheme, www, trailing slash or .git, all lowercase."""
    parts = urlsplit(url.strip())
    host = parts.netloc.lower().removeprefix("www.")
    return f"{host}{parts.path.rstrip('/').removesuffix('.git')}".lower()


def host_of(url: str) -> str:
    return (urlsplit(url).hostname or "").lower().removeprefix("www.")


def link(entry: Json) -> str:
    """The server's own folder, so that servers of one monorepo have different links."""
    path = entry.get("path", "")
    return f"{entry['repo']}/tree/HEAD/{path}" if path else str(entry["repo"])


def read_entry(path: Path) -> tuple[Json | None, str | None]:
    try:
        data = tomllib.loads(path.read_text(encoding="utf-8"))
    except tomllib.TOMLDecodeError as exc:
        return None, f"entries/{path.name}: not valid TOML ({exc})"
    except UnicodeDecodeError:
        return None, f"entries/{path.name}: not UTF-8 text"
    return {**data, "slug": path.stem}, None


def load_entries(root: Path = ROOT) -> list[Json]:
    entries = []
    for path in sorted((root / "entries").glob("*.toml")):
        entry, error = read_entry(path)
        if entry is None:
            raise ValueError(error)
        entries.append(entry)
    return entries


def load_categories(root: Path = ROOT) -> list[Json]:
    data = tomllib.loads((root / "data" / "categories.toml").read_text(encoding="utf-8"))
    return list(data["category"])


def load_blocked(root: Path = ROOT) -> set[str]:
    lines = (root / "data" / "blocked_domains.txt").read_text(encoding="utf-8").splitlines()
    return {line.strip().lower() for line in lines if line.strip() and not line.startswith("#")}


def load_health(root: Path = ROOT) -> Json:
    path = root / "data" / "health.json"
    if not path.exists():
        return {"checked": None, "entries": {}}
    data: Json = json.loads(path.read_text(encoding="utf-8"))
    return data
