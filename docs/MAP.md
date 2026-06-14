---
project: liccheck
phase: MAP
artifact: MAP.md
created: 2026-06-14 14:06 UTC
status: in-progress
---

# MAP: liccheck

## Codebase Overview

New greenfield Python CLI. Six source modules: licenses.py (SPDX normalize+categorize, ~40-entry curated map), parser.py (PEP 621 + poetry + requirements.txt via regex, no TOML lib), policy.py (allow/deny Policy dataclass with JSON load), registry.py (offline license DB for ~50 common Python packages), check.py (Finding dataclass + check_project + summarize + render), cli.py (argparse entry point with --json, --quiet, --allow-unknown, --policy, --version). 42 pytest tests across 6 test files; CLI tests spawn subprocess with PYTHONPATH=src env. Layout: src/liccheck/, tests/, pyproject.toml (setuptools, zero runtime deps).

## Tech Stack

Python 3.10+, stdlib only (argparse, re, json, dataclasses, pathlib). Zero runtime dependencies. pytest 9.0.3 as dev/test dependency. setuptools>=68 build backend. No third-party packages at runtime.

## Entry Points

- _To be filled during MAP interview_

## Open Questions

1. _Boundary of scope?_
2. _External dependencies?_
3. _Test coverage baseline?_


---

## Sign-off

- [ ] **PM**: Pending
- [ ] **DEV**: Pending
