from __future__ import annotations

import json
from pathlib import Path

import pytest
from common import ROOT, load_entries
from conftest import SERVER, SLUG, SOURCE_ONLY, server, write_entry
from render import item, main, outputs

EMPTY: dict[str, object] = {"checked": None, "entries": {}}
ENTRY = {"slug": SLUG, **SERVER}


def health(**info: object) -> dict[str, object]:
    return {"checked": "2026-12-23", "entries": {SLUG: {"state": "ok", "license": "MIT", **info}}}


def test_item() -> None:
    assert item(ENTRY, health(in_registry=True)) == (
        "- [Email Integration](https://github.com/username/email-integration-mcp) - Sends email "
        "and manages mail accounts. npm `@username/email-integration-mcp`, MIT, TypeScript, "
        "in the MCP registry."
    )


def test_registry_badge_follows_the_check() -> None:
    assert "in the MCP registry" in item(ENTRY, EMPTY), "declared, not checked yet"
    assert "in the MCP registry" not in item(ENTRY, health(state="broken"))
    assert item(ENTRY, health(state="broken")).endswith("**broken**.")
    assert "unknown" not in item(ENTRY, health(state="unknown"))


@pytest.mark.parametrize(
    ("kind", "package", "text"),
    [
        ("pypi", "x", "PyPI `x`"),
        ("oci", "ghcr.io/a/b", "Docker image `ghcr.io/a/b`"),
        ("none", "", "Install from source"),
        ("mcpb", "https://github.com/a/b/releases/x.mcpb", "MCP bundle,"),
    ],
)
def test_package_text(kind: str, package: str, text: str) -> None:
    assert text in item({**ENTRY, "registry_type": kind, "package": package}, EMPTY)


def test_monorepo_link_and_tags() -> None:
    line = item({**ENTRY, "path": "src/email", "official": True, "maintainer": True}, EMPTY)
    assert "(https://github.com/username/email-integration-mcp/tree/HEAD/src/email)" in line
    assert "TypeScript, official, in the MCP registry, (maintainer)." in line


def test_readme(repo: Path) -> None:
    readme = outputs(repo)[repo / "README.md"]
    assert "**2 servers**, 1 of them in the official MCP registry." in readme
    assert readme.index("**Add your MCP server:**") < readme.index("## Contents")
    assert readme.index("## Work and Messaging") < readme.index("## Files, Notes and Research")
    assert "## Databases" not in readme


def test_servers_json_holds_the_entry_fields_and_health(repo: Path) -> None:
    data = json.loads(outputs(repo)[repo / "servers.json"])
    first = data["servers"][0]
    assert data["count"] == 2 and first["name"] == "Email Integration"
    assert {**SERVER, "health": "unchecked", "in_registry": True}.items() <= first.items()
    assert data["servers"][1]["package"] == "" and data["servers"][1]["in_registry"] is False


def test_docs_pages(repo: Path) -> None:
    files = outputs(repo)
    assert "[Notes]" in files[repo / "docs" / "categories" / "files.md"]
    listed, _, others = files[repo / "docs" / "servers-in-the-mcp-registry.md"].partition(
        "## Not in the registry (1)"
    )
    assert "[Email Integration]" in listed and "[Notes]" in others


def test_check_flag(repo: Path) -> None:
    assert main([], repo) == 0 and main(["--check"], repo) == 0
    write_entry(repo, SLUG, server(blurb="Sends mail."))
    write_entry(repo, "someone-notes-mcp", SOURCE_ONLY)
    assert main(["--check"], repo) == 1


def test_every_seed_entry_is_in_the_readme() -> None:
    readme = outputs(ROOT)[ROOT / "README.md"]
    assert all(entry["blurb"] in readme for entry in load_entries(ROOT))
