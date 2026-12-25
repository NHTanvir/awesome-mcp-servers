from __future__ import annotations

import json
from pathlib import Path
from typing import Any

import pytest
from check_entry import RateLimitedError
from conftest import GITHUB, NPM, SLUG, FakeWeb, github, server, write_entry
from health import main

NOW = ["--now", "2026-12-23"]


def saved(repo: Path) -> dict[str, Any]:
    data: dict[str, Any] = json.loads((repo / "data" / "health.json").read_text())
    return data["entries"][SLUG]  # type: ignore[no-any-return]


def test_healthy_run(repo: Path, web: FakeWeb, capsys: pytest.CaptureFixture[str]) -> None:
    assert main(NOW, repo, web) == 0
    assert "All entries are healthy (checked 2026-12-23)" in capsys.readouterr().out
    assert saved(repo) == {
        "license": "MIT",
        "pushed_at": "2026-12-01T00:00:00Z",
        "in_registry": True,
        "state": "ok",
    }


def test_states(repo: Path, web: FakeWeb) -> None:
    web.pages[GITHUB] = github("username/email-integration-mcp", pushed_at="2025-01-01T00:00:00Z")
    assert main(NOW, repo, web) == 1 and saved(repo)["state"] == "stale"
    web.pages[NPM] = 503
    main(NOW, repo, web)
    assert saved(repo)["state"] == "unknown"
    web.pages[NPM] = 404
    main(NOW, repo, web)
    assert saved(repo)["state"] == "broken" and "npm has no package" in saved(repo)["note"]


def test_rate_limit_exits_3_without_marking(repo: Path, capsys: pytest.CaptureFixture[str]) -> None:
    def limited(url: str) -> tuple[int, str]:
        raise RateLimitedError(url)

    assert main(NOW, repo, limited) == 3
    assert "nothing was marked" in capsys.readouterr().err
    assert not (repo / "data" / "health.json").exists()


def test_report(repo: Path, web: FakeWeb) -> None:
    write_entry(repo, SLUG, server(registry_name=""))
    web.pages[GITHUB] = github("username/renamed")
    report = repo / "report.md"
    assert main([*NOW, "--no-write", "--report", str(report)], repo, web) == 1
    text = report.read_text()
    assert f'- moved: entries/{SLUG}.toml, set repo = "https://github.com/username/renamed"' in text
    assert 'registry_name "io.github.username/email-integration-mcp"' in text
    assert not (repo / "data" / "health.json").exists()
