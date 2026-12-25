"""Validate entries/*.toml without network access. Exit 1 and print each problem if any fail.

Usage: python scripts/validate.py                    (every entry)
       python scripts/validate.py entries/a.toml     (only these files, duplicates against all)
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

from common import (
    LANGUAGES,
    OPTIONAL,
    PACKAGE_TYPES,
    REQUIRED,
    ROOT,
    SLUG,
    TRANSPORTS,
    Json,
    github_repo,
    host_of,
    load_blocked,
    load_categories,
    normalize_url,
    read_entry,
    slugify,
)

MAX_BLURB = 140
BOOLEANS = ("official", "maintainer")
MAY_BE_EMPTY = ("package", "registry_name")
REGISTRY_NAME = re.compile(r"[A-Za-z0-9.-]+/[A-Za-z0-9._-]+")
PACKAGE_FORMS = {
    "npm": re.compile(r"(@[a-z0-9~-][a-z0-9._~-]*/)?[a-z0-9~-][a-z0-9._~-]*"),
    "pypi": re.compile(r"[A-Za-z0-9]([A-Za-z0-9._-]*[A-Za-z0-9])?"),
    "nuget": re.compile(r"[A-Za-z0-9_][A-Za-z0-9_.-]*"),
    "cargo": re.compile(r"[A-Za-z][A-Za-z0-9_-]*"),
    "oci": re.compile(r"[a-z0-9.-]+\.[a-z]+/[a-z0-9._/-]+(:[\w.-]+)?"),
    "mcpb": re.compile(r"https://\S+\.mcpb"),
}
SALES_WORDS = re.compile(
    r"#\s?1\b|\b(best|ultimate|leading|world[- ]class|revolutionary|game[- ]chang\w+|"
    r"cutting[- ]edge|blazing\w*|must[- ]have|unrivall?ed)\b",
    re.IGNORECASE,
)


def _check_types(label: str, fields: Json) -> list[str]:
    problems = []
    for key, value in fields.items():
        if key in BOOLEANS and not isinstance(value, bool):
            problems.append(f"{label}: '{key}' must be true or false")
        elif key not in BOOLEANS and not isinstance(value, str):
            problems.append(f"{label}: '{key}' must be a string")
        elif key not in BOOLEANS and key not in MAY_BE_EMPTY and not value.strip():
            problems.append(f"{label}: '{key}' must not be empty")
    return problems


def _check_enums(label: str, fields: Json, categories: set[str]) -> list[str]:
    if fields["transport"] == "sse":
        return [f"{label}: the sse transport is deprecated; use streamable-http or stdio"]
    allowed = (
        ("registry_type", PACKAGE_TYPES),
        ("transport", TRANSPORTS),
        ("language", tuple(LANGUAGES)),
        ("category", tuple(sorted(categories))),
    )
    return [
        f"{label}: {key} must be one of {', '.join(values)}"
        for key, values in allowed
        if fields[key] not in values
    ]


def _check_repo(label: str, stem: str, fields: Json, blocked: set[str]) -> list[str]:
    host = host_of(fields["repo"])
    if host in blocked:
        return [f"{label}: '{host}' is a shortener or directory; link the GitHub repository"]
    repo = github_repo(fields["repo"])
    if repo is None:
        return [
            f"{label}: 'repo' must be a GitHub repository root (https://github.com/owner/name); "
            "a hosted server without source belongs in awesome-remote-mcp-servers"
        ]
    base = slugify(repo)
    if not SLUG.fullmatch(stem) or (stem != base and not stem.startswith(f"{base}-")):
        return [
            f"{label}: rename the file to entries/{base}.toml, or in a monorepo to "
            f"entries/{base}-<package>.toml"
        ]
    path = fields.get("path", "")
    if path and any(part in ("", ".", "..") for part in path.split("/")):
        return [f"{label}: 'path' must be a folder in the repository, such as 'src/git'"]
    return []


def _check_package(label: str, fields: Json) -> list[str]:
    kind, package, name = fields["registry_type"], fields["package"], fields["registry_name"]
    problems = []
    if kind == "none" and package:
        problems.append(f"{label}: package must be \"\" when registry_type is 'none'")
    elif kind in PACKAGE_FORMS and not PACKAGE_FORMS[kind].fullmatch(package):
        problems.append(f"{label}: '{package}' is not a valid {kind} identifier")
    if name and not REGISTRY_NAME.fullmatch(name):
        problems.append(
            f"{label}: registry_name must look like io.github.owner/server, "
            'or "" when the server is not in the MCP registry'
        )
    return problems


def _check_blurb(label: str, blurb: str, name: str) -> list[str]:
    problems = []
    if re.match(rf"{re.escape(name)}(?=[\s.,!?:-])", blurb, re.IGNORECASE):
        problems.append(f"{label}: blurb must not start with the name '{name}'")
    if not re.match(r"^[A-Z0-9]", blurb) or not blurb.endswith("."):
        problems.append(f"{label}: blurb must start with a capital letter and end with a period")
    if len(blurb) > MAX_BLURB:
        problems.append(f"{label}: blurb is {len(blurb)} characters; the limit is {MAX_BLURB}")
    if "://" in blurb or "](" in blurb or "`" in blurb:
        problems.append(f"{label}: blurb must be plain text without links or code")
    sales = SALES_WORDS.search(blurb)
    if sales:
        problems.append(f"{label}: blurb must say what it does; remove '{sales.group(0)}'")
    return problems


def check_entry(entry: Json, categories: set[str], blocked: set[str]) -> list[str]:
    label = f"entries/{entry['slug']}.toml"
    fields = {k: v for k, v in entry.items() if k != "slug"}
    problems = [f"{label}: missing required field '{key}'" for key in REQUIRED if key not in fields]
    unknown = set(fields) - set(REQUIRED) - set(OPTIONAL)
    if unknown:
        problems.append(f"{label}: unknown field(s) {', '.join(sorted(unknown))}")
    problems = problems or _check_types(label, fields)
    if problems:
        return problems
    problems = _check_enums(label, fields, categories)
    problems += _check_repo(label, entry["slug"], fields, blocked)
    problems += _check_package(label, fields)
    return problems + _check_blurb(label, fields["blurb"], fields["name"])


def _keys(entry: Json) -> list[str]:
    """What must be unique: the package, and the repo together with its package."""
    package = str(entry.get("package", "")).lower()
    kind = str(entry.get("registry_type", ""))
    keys = [f"{normalize_url(str(entry.get('repo', '')))} with package '{package}'"]
    return [*keys, f"{kind} package '{package}'"] if package else keys


def validate(root: Path = ROOT, only: set[str] | None = None) -> list[str]:
    """Check every entry, or only the slugs in `only` (duplicates are checked against all)."""
    categories = {str(c["id"]) for c in load_categories(root)}
    blocked = load_blocked(root)
    problems: list[str] = []
    seen: dict[str, str] = {}
    for path in sorted((root / "entries").glob("*.toml")):
        selected = only is None or path.stem in only
        entry, error = read_entry(path)
        if entry is None:
            problems += [str(error)] if selected else []
            continue
        if selected:
            problems += check_entry(entry, categories, blocked)
        for key in _keys(entry):
            other = seen.setdefault(key, path.stem)
            if other != path.stem and (selected or other in (only or ())):
                new, old = (path.stem, other) if selected else (other, path.stem)
                problems.append(
                    f"entries/{new}.toml: {key} is already in entries/{old}.toml; edit that file "
                    "instead"
                )
                break
    return problems


def main(argv: list[str], root: Path = ROOT) -> int:
    missing = [arg for arg in argv if not (root / "entries" / f"{Path(arg).stem}.toml").exists()]
    if missing:
        print("\n".join(f"{arg}: file not found" for arg in missing))
        return 1
    only = {Path(arg).stem for arg in argv} if argv else None
    problems = validate(root, only)
    for problem in problems:
        print(problem)
    checked = len(only) if only is not None else len(list((root / "entries").glob("*.toml")))
    print(f"{checked} entries checked, {len(problems)} problems")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
