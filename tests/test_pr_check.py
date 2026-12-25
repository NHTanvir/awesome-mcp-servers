from __future__ import annotations

import subprocess
from pathlib import Path

import pytest
from conftest import server, write_entry
from pr_check import check_pr, main

NEW = server(
    name="New", repo="https://github.com/new/mcp", package="@new/mcp", registry_name="io.new/mcp"
)


def test_pr_with_one_valid_entry_passes(repo: Path) -> None:
    write_entry(repo, "new-mcp", NEW)
    assert check_pr([("A", "entries/new-mcp.toml")], repo) == []


@pytest.mark.parametrize(
    "path",
    [
        "README.md",
        "servers.json",
        "data/health.json",
        "docs/categories/work.md",
        "docs/servers-in-the-mcp-registry.md",
    ],
)
def test_pr_touching_generated_file_fails(repo: Path, path: str) -> None:
    write_entry(repo, "new-mcp", NEW)
    problems = check_pr([("A", "entries/new-mcp.toml"), ("M", path)], repo)
    assert len(problems) == 1 and problems[0].startswith(f"{path} is generated after merge")


def test_one_server_per_pr_and_nothing_else(repo: Path) -> None:
    write_entry(repo, "new-mcp", NEW)
    two = [("A", "entries/new-mcp.toml"), ("M", "entries/someone-notes-mcp.toml")]
    assert check_pr(two, repo)[0].startswith("one entry per PR; this PR changes 2")
    mixed = [("A", "entries/new-mcp.toml"), ("M", "docs/vs-punkpeye.md")]
    assert "also changed: docs/vs-punkpeye.md" in check_pr(mixed, repo)[0]


def _git(repo: Path, *args: str) -> None:
    identity = ["-c", "user.name=t", "-c", "user.email=t@example.com"]
    subprocess.run(["git", *identity, *args], cwd=repo, check=True, capture_output=True)


def test_main_against_git_base(repo: Path) -> None:
    _git(repo, "init", "-b", "develop")
    _git(repo, "add", "-A")
    _git(repo, "commit", "-m", "base")
    _git(repo, "checkout", "-b", "pr")
    write_entry(repo, "new-mcp", NEW)
    _git(repo, "add", "-A")
    _git(repo, "commit", "-m", "add")
    assert main(["--base", "develop"], repo) == 0
    out = repo / "outputs"
    assert main(["--base", "develop", "--outputs", str(out)], repo) == 0
    assert out.read_text() == "code=false\nentries=entries/new-mcp.toml\n"
