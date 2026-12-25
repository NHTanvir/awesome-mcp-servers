from __future__ import annotations

from datetime import date
from pathlib import Path
from typing import Any

import pytest
from check_entry import Lookup, RateLimitedError, check, main, package_url
from conftest import (
    GITHUB,
    NPM,
    PACKAGE,
    RECORD,
    REGISTRY_NAME,
    SLUG,
    FakeWeb,
    github,
    record,
    server,
)

TODAY = date(2026, 12, 23)


def run(web: FakeWeb, **changes: object) -> tuple[list[str], list[str], dict[str, Any]]:
    return check({"slug": SLUG, **server(**changes)}, Lookup(web), TODAY)


def test_healthy_server(web: FakeWeb) -> None:
    problems, warnings, facts = run(web)
    assert (problems, warnings) == ([], [])
    assert facts["in_registry"] is True and facts["license"] == "MIT" and facts["stale"] is False


def test_registry_name_mismatch_fails(web: FakeWeb) -> None:
    web.pages[NPM] = {"mcpName": "io.github.someone/else"}
    problems, _, _ = run(web)
    assert problems == [
        f"the npm package says its registry name is 'io.github.someone/else', not '{REGISTRY_NAME}'"
    ]
    web.pages[NPM] = {}
    assert run(web)[0] == [f"the npm package has no mcpName; the entry says '{REGISTRY_NAME}'"]


def test_missing_package_fails(web: FakeWeb) -> None:
    del web.pages[NPM]
    assert run(web)[0] == [f"npm has no package '{PACKAGE}'"]


def test_registry_record_must_exist_be_active_and_match(web: FakeWeb) -> None:
    web.pages[RECORD] = record(REGISTRY_NAME, "@other/package")
    assert "lists @other/package" in run(web)[0][0]
    web.pages[RECORD] = record(REGISTRY_NAME, PACKAGE, status="deprecated")
    assert "is deprecated in the MCP registry, not active" in run(web)[0][0]
    del web.pages[RECORD]
    assert run(web)[0] == [f"the MCP registry has no server '{REGISTRY_NAME}'"]


def test_unknown_registry_shape_is_a_warning(web: FakeWeb) -> None:
    web.pages[RECORD] = {"unexpected": True}
    problems, warnings, _ = run(web)
    assert problems == [] and warnings == ["the MCP registry answered in an unknown shape"]


def test_repository_rules(web: FakeWeb) -> None:
    name = "username/email-integration-mcp"
    web.pages[GITHUB] = github(name, archived=True, license=None)
    assert run(web)[0] == [
        "the repository is archived",
        "GitHub finds no license in the repository",
    ]
    web.pages[GITHUB] = github("username/new-name", pushed_at="2025-12-01T00:00:00Z")
    problems, _, facts = run(web)
    assert problems == [] and facts["stale"] is True
    assert facts["moved_to"] == "https://github.com/username/new-name"
    del web.pages[GITHUB]
    assert run(web)[0] == [f"repository {name} not found"]


def test_monorepo_folder_must_exist(web: FakeWeb) -> None:
    assert run(web, path="src/email")[0] == ["the repository has no folder 'src/email'"]
    web.pages[f"{GITHUB}/contents/src/email"] = []
    assert run(web, path="src/email")[0] == []


def test_pypi_marker(web: FakeWeb) -> None:
    page: dict[str, Any] = {"info": {"description": f"# Mail\n<!-- mcp-name: {REGISTRY_NAME} -->"}}
    web.pages["pypi.org/pypi/email-mcp/json"] = page
    web.pages[RECORD] = record(REGISTRY_NAME, "email-mcp")
    assert run(web, registry_type="pypi", package="email-mcp")[0] == []
    _, _, facts = run(web, registry_type="pypi", package="email-mcp", registry_name="")
    assert facts["unlisted_name"] == REGISTRY_NAME
    page["info"]["description"] = "mcp-name: io.github.other/x"
    assert "the pypi package says" in run(web, registry_type="pypi", package="email-mcp")[0][0]


def test_image_tags_do_not_matter(web: FakeWeb) -> None:
    web.pages["hub.docker.com/v2/repositories/acme/mail/"] = {}
    web.pages[RECORD] = record(REGISTRY_NAME, "docker.io/acme/mail:1.4.0")
    assert run(web, registry_type="oci", package="docker.io/acme/mail")[0] == []


@pytest.mark.parametrize("status", [0, 429, 500, 503])
def test_no_answer_is_a_warning_not_a_problem(web: FakeWeb, status: int) -> None:
    web.pages[NPM] = status
    problems, warnings, facts = run(web)
    assert problems == [] and "no answer from" in warnings[0]
    assert facts["in_registry"] is True, "the other checks still run"


@pytest.mark.parametrize(
    ("kind", "package", "address"),
    [
        ("npm", "@a/b", "https://registry.npmjs.org/@a/b/latest"),
        ("pypi", "x", "https://pypi.org/pypi/x/json"),
        ("nuget", "Acme.Mail", "https://api.nuget.org/v3-flatcontainer/acme.mail/index.json"),
        ("cargo", "x", "https://crates.io/api/v1/crates/x"),
        ("oci", "docker.io/a/b:1", "https://hub.docker.com/v2/repositories/a/b/"),
        (
            "oci",
            "ghcr.io/a/b",
            "https://ghcr.io/token?service=ghcr.io&scope=repository:a/b:pull",
        ),
    ],
)
def test_package_addresses(kind: str, package: str, address: str) -> None:
    assert package_url(kind, package)[0] == address


def test_private_or_missing_ghcr_image_fails(web: FakeWeb) -> None:
    web.pages["ghcr.io/token?service=ghcr.io&scope=repository:a/b:pull"] = 403
    problems, _, _ = run(web, registry_type="oci", package="ghcr.io/a/b", registry_name="")
    assert problems == ["oci has no package 'ghcr.io/a/b'"]


def test_main(repo: Path, web: FakeWeb, capsys: pytest.CaptureFixture[str]) -> None:
    path = str(repo / "entries" / f"{SLUG}.toml")
    assert main([path], web) == 0
    assert "repository, package and registry record found" in capsys.readouterr().out
    del web.pages[NPM]
    assert main([path], web) == 1

    def limited(url: str) -> tuple[int, str]:
        raise RateLimitedError(url)

    assert main([path], limited) == 0
    assert "rate limit is used up; not checked" in capsys.readouterr().out
