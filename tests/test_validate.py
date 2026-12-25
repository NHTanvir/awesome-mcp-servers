from __future__ import annotations

from pathlib import Path

import pytest
from conftest import ROOT, SERVER, SLUG, SOURCE_ONLY, server, write_entry
from validate import main, validate

E = f"entries/{SLUG}.toml"


def test_seed_entries_are_valid() -> None:
    assert validate(ROOT) == []


def test_fixture_entries_pass(repo: Path) -> None:
    assert validate(repo) == []


@pytest.mark.parametrize("key", list(SERVER))
def test_missing_required_field_fails(repo: Path, key: str) -> None:
    write_entry(repo, SLUG, {k: v for k, v in SERVER.items() if k != key})
    assert validate(repo) == [f"{E}: missing required field '{key}'"]


def test_unknown_field_and_types(repo: Path) -> None:
    write_entry(repo, SLUG, server(stars=5))
    assert validate(repo) == [f"{E}: unknown field(s) stars"]
    write_entry(repo, SLUG, server(official="no", package=1, blurb=""))
    assert validate(repo) == [
        f"{E}: 'package' must be a string",
        f"{E}: 'official' must be true or false",
        f"{E}: 'blurb' must not be empty",
    ]


def test_slug_must_equal_file_name(repo: Path) -> None:
    (repo / E).unlink()
    write_entry(repo, "email", SERVER)
    assert validate(repo) == [
        f"entries/email.toml: rename the file to {E}, or in a monorepo to "
        f"entries/{SLUG}-<package>.toml"
    ]
    (repo / "entries" / "email.toml").unlink()
    write_entry(repo, f"{SLUG}-smtp", SERVER)
    assert validate(repo) == []


@pytest.mark.parametrize(
    "url",
    [
        "https://github.com/Username/Email-Integration-MCP",
        "https://github.com/username/email-integration-mcp/",
        "https://www.github.com/username/email-integration-mcp.git",
    ],
)
def test_duplicate_repo_and_package_after_normalization_fails(repo: Path, url: str) -> None:
    write_entry(repo, f"{SLUG}-copy", server(repo=url, package="@username/email-integration-mcp"))
    problems = " | ".join(validate(repo, {f"{SLUG}-copy"}))
    assert f"is already in {E}; edit that file instead" in problems


def test_same_package_from_another_repo_fails(repo: Path) -> None:
    write_entry(repo, "fork-email", server(repo="https://github.com/fork/email"))
    problems = validate(repo, {"fork-email"})
    assert problems == [
        "entries/fork-email.toml: npm package '@username/email-integration-mcp' is already in "
        f"{E}; edit that file instead"
    ]


def test_two_packages_of_one_monorepo_pass(repo: Path) -> None:
    other = server(package="@username/calendar-mcp", registry_name="", path="src/calendar")
    write_entry(repo, f"{SLUG}-calendar", other)
    assert validate(repo) == []


@pytest.mark.parametrize(
    ("changes", "message"),
    [
        ({"transport": "sse"}, "the sse transport is deprecated"),
        ({"transport": "http"}, "transport must be one of stdio, streamable-http"),
        ({"registry_type": "gem"}, "registry_type must be one of npm, pypi, nuget, cargo"),
        ({"language": "TypeScript"}, "language must be one of typescript"),
        ({"category": "misc"}, "category must be one of browsers, cloud"),
        ({"registry_type": "none"}, 'package must be ""'),
        ({"package": ""}, "'' is not a valid npm identifier"),
        ({"package": "Email MCP"}, "'Email MCP' is not a valid npm identifier"),
        ({"registry_type": "oci", "package": "owner/image"}, "not a valid oci identifier"),
        ({"registry_name": "email-integration"}, "registry_name must look like"),
        ({"path": "/src"}, "'path' must be a folder in the repository"),
        ({"path": "src/../x"}, "'path' must be a folder in the repository"),
        ({"blurb": "sends email."}, "capital letter"),
        ({"blurb": "S" * 140 + "."}, "141 characters; the limit is 140"),
        ({"blurb": "The best mail server."}, "remove 'best'"),
        ({"blurb": "Email Integration: sends mail."}, "must not start with the name"),
    ],
)
def test_field_rules(repo: Path, changes: dict[str, object], message: str) -> None:
    write_entry(repo, SLUG, server(**changes))
    problems = validate(repo)
    assert len(problems) == 1 and message in problems[0]


@pytest.mark.parametrize(
    ("kind", "package"),
    [
        ("npm", "plain-package"),
        ("pypi", "awslabs.aws-api-mcp-server"),
        ("nuget", "Knapcode.SampleMcpServer"),
        ("cargo", "widget-mcp"),
        ("oci", "ghcr.io/owner/name:1.0"),
        ("mcpb", "https://github.com/a/b/releases/download/v1/server.mcpb"),
    ],
)
def test_package_forms(repo: Path, kind: str, package: str) -> None:
    write_entry(repo, SLUG, server(registry_type=kind, package=package))
    assert validate(repo) == []


def test_repo_rules(repo: Path) -> None:
    write_entry(repo, SLUG, server(repo="https://glama.ai/mcp/servers/x"))
    assert "'glama.ai' is a shortener or directory" in validate(repo)[0]
    write_entry(repo, SLUG, server(repo="https://mcp.example.com/mcp"))
    assert "belongs in awesome-remote-mcp-servers" in validate(repo)[0]


def test_bad_toml_and_main(repo: Path, capsys: pytest.CaptureFixture[str]) -> None:
    (repo / "entries" / "bad.toml").write_text("name = \n", encoding="utf-8")
    assert main(["entries/bad.toml"], repo) == 1
    assert "entries/bad.toml: not valid TOML" in capsys.readouterr().out
    write_entry(repo, "someone-notes-mcp", SOURCE_ONLY)
    assert main(["entries/someone-notes-mcp.toml"], repo) == 0
    assert main(["entries/nope.toml"], repo) == 1
