from __future__ import annotations

import json
import shutil
from pathlib import Path
from typing import Any
from urllib.parse import unquote

import pytest

ROOT = Path(__file__).resolve().parent.parent
REGISTRY_NAME = "io.github.username/email-integration-mcp"
PACKAGE = "@username/email-integration-mcp"
SERVER: dict[str, object] = {
    "name": "Email Integration",
    "repo": "https://github.com/username/email-integration-mcp",
    "registry_type": "npm",
    "package": PACKAGE,
    "transport": "stdio",
    "registry_name": REGISTRY_NAME,
    "language": "typescript",
    "category": "work",
    "official": False,
    "blurb": "Sends email and manages mail accounts.",
}
SOURCE_ONLY: dict[str, object] = {
    "name": "Notes",
    "repo": "https://github.com/someone/notes-mcp",
    "registry_type": "none",
    "package": "",
    "transport": "stdio",
    "registry_name": "",
    "language": "python",
    "category": "files",
    "official": False,
    "blurb": "Reads a folder of notes.",
}
SLUG = "username-email-integration-mcp"


def server(**overrides: object) -> dict[str, object]:
    return {**SERVER, **overrides}


def write_entry(repo: Path, slug: str, data: dict[str, object]) -> Path:
    path = repo / "entries" / f"{slug}.toml"
    path.write_text("".join(f"{k} = {json.dumps(v)}\n" for k, v in data.items()), encoding="utf-8")
    return path


@pytest.fixture
def repo(tmp_path: Path) -> Path:
    shutil.copytree(ROOT / "data", tmp_path / "data", ignore=shutil.ignore_patterns("health.json"))
    (tmp_path / "entries").mkdir()
    write_entry(tmp_path, SLUG, SERVER)
    write_entry(tmp_path, "someone-notes-mcp", SOURCE_ONLY)
    return tmp_path


def github(name: str, **changes: object) -> dict[str, object]:
    base = {"full_name": name, "archived": False, "pushed_at": "2026-12-01T00:00:00Z"}
    return {**base, "license": {"spdx_id": "MIT"}, **changes}


def record(name: str, *packages: str, status: str = "active") -> dict[str, object]:
    meta = {"io.modelcontextprotocol.registry/official": {"status": status}}
    listed = [{"registryType": "npm", "identifier": package} for package in packages]
    return {"server": {"name": name, "packages": listed}, "_meta": meta}


class FakeWeb:
    """Answers from {address without https://: JSON body or status}; 404 for anything else."""

    def __init__(self, pages: dict[str, Any]) -> None:
        self.pages = pages
        self.calls: list[str] = []

    def __call__(self, url: str) -> tuple[int, str]:
        self.calls.append(url)
        page = self.pages.get(unquote(url).removeprefix("https://"), 404)
        return (page, "") if isinstance(page, int) else (200, json.dumps(page))


GITHUB = "api.github.com/repos/username/email-integration-mcp"
NPM = f"registry.npmjs.org/{PACKAGE}/latest"
RECORD = f"registry.modelcontextprotocol.io/v0.1/servers/{REGISTRY_NAME}/versions/latest"


@pytest.fixture
def web() -> FakeWeb:
    return FakeWeb(
        {
            GITHUB: github("username/email-integration-mcp"),
            "api.github.com/repos/someone/notes-mcp": github("someone/notes-mcp"),
            NPM: {"name": PACKAGE, "mcpName": REGISTRY_NAME},
            RECORD: record(REGISTRY_NAME, PACKAGE),
        }
    )
