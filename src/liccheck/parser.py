"""Parse Python project dependency manifests (pyproject.toml / requirements.txt)."""
from __future__ import annotations

import re
from pathlib import Path

# PEP 508-ish: name[extras]==1.2.3 ; markers  — we only need the name
_REQ_PATTERN = re.compile(
    r"^\s*(?P<name>[A-Za-z0-9_.\-]+)\s*"
    r"(?:\[.*?\])?\s*"
    r"(?:[=<>~!]+[^;\s]*)?\s*"
    r"(?:;.*)?$"
)

# PEP 621 pyproject.toml — we use a tiny regex parser, not full TOML lib,
# because pyproject.toml is well-structured for our needs.
# Match a quoted dep string anywhere in the (possibly single-line) list body.
_PYPROJECT_DEP_RE = re.compile(
    r"""['"](?P<name>[A-Za-z0-9_.\-]+)(?:\[[^\]]*\])?(?P<spec>[^'"]*)['"]"""
)


def parse_requirements_txt(text: str) -> list[str]:
    """Extract package names from a requirements.txt content string."""
    out: list[str] = []
    for line in text.splitlines():
        line = line.split("#", 1)[0].strip()
        if not line or line.startswith("-"):
            continue
        m = _REQ_PATTERN.match(line)
        if m:
            out.append(m.group("name"))
    return out


def parse_pyproject_toml(text: str) -> list[str]:
    """Extract dependency names from a pyproject.toml content string.

    Handles the ``[project]`` and ``[tool.poetry.dependencies]`` blocks.
    We use regex (no tomli/tomllib dep) for zero-dependency portability.
    """
    out: list[str] = []
    # Find the [project] ... [tool...] block
    proj_match = re.search(
        r"\[project\](.*?)(?:^\[|\Z)", text, flags=re.DOTALL | re.MULTILINE
    )
    if proj_match:
        body = proj_match.group(1)
        # The "dependencies" key — find its list
        dep_match = re.search(
            r"^\s*dependencies\s*=\s*\[(.*?)\]",
            body,
            flags=re.DOTALL | re.MULTILINE,
        )
        if dep_match:
            for m in _PYPROJECT_DEP_RE.finditer(dep_match.group(1)):
                out.append(m.group("name"))
        # Optional dependencies — PEP 621 inline format:
        #   [project.optional-dependencies]
        #   test = ["pytest>=7.0"]
        opt_block = re.search(
            r"\[project\.optional-dependencies\](.*?)(?:^\[|\Z)",
            text,
            flags=re.DOTALL | re.MULTILINE,
        )
        if opt_block:
            for m in _PYPROJECT_DEP_RE.finditer(opt_block.group(1)):
                out.append(m.group("name"))
    # Poetry-style [tool.poetry.dependencies]
    poetry_match = re.search(
        r"\[tool\.poetry\.dependencies\](.*?)(?:^\[|\Z)",
        text,
        flags=re.DOTALL | re.MULTILINE,
    )
    if poetry_match:
        for line in poetry_match.group(1).splitlines():
            line = line.split("#", 1)[0].strip()
            if not line or line.startswith("["):
                continue
            if "=" not in line:
                continue
            key = line.split("=", 1)[0].strip().strip('"').strip("'")
            if key and key != "python":
                out.append(key)
    # de-dup, preserve order
    seen = set()
    deduped = []
    for n in out:
        k = n.lower()
        if k not in seen:
            seen.add(k)
            deduped.append(n)
    return deduped


def collect_deps(project_dir: str | Path) -> list[str]:
    """Return a list of declared dependency names for a project directory."""
    project_dir = Path(project_dir)
    names: list[str] = []
    pp = project_dir / "pyproject.toml"
    if pp.exists():
        names.extend(parse_pyproject_toml(pp.read_text(encoding="utf-8")))
    req = project_dir / "requirements.txt"
    if req.exists():
        names.extend(parse_requirements_txt(req.read_text(encoding="utf-8")))
    seen = set()
    out = []
    for n in names:
        k = n.lower()
        if k not in seen:
            seen.add(k)
            out.append(n)
    return out
