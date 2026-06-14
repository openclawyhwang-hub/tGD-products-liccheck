---
project: liccheck
phase: DEFINE
artifact: PRD.md
created: 2026-06-14 14:06 UTC
status: in-progress
---

# PRD: liccheck

## Target Users

- Python project maintainers running CI who want a fast linter
- Compliance teams auditing dependency licenses in monorepos
- Solo devs who want a zero-dep checker that runs in under 100ms

## Success Metric

- `pytest` exits 0 with all 42 tests passing (real exit code, not claim)
- `liccheck .` on liccheck itself returns exit 0 (clean)
- `liccheck .` on a project with a GPL dep returns exit 2
- `liccheck .` with a non-DB package returns exit 1
- End-to-end CLI subprocess test runs in <2 seconds total

## Scope (In)

- Parse pyproject.toml (PEP 621 inline + poetry [tool.poetry.dependencies])
- Parse requirements.txt (incl. extras, markers, comments)
- Offline license DB of ~50 top Python packages (requests, flask, django, fastapi, numpy, pandas, boto3, cryptography, pytest, etc.)
- Categorize into permissive / copyleft / weak-copyleft / public-domain / unknown
- JSON + text output modes
- CI-friendly exit codes: 0=clean, 1=unknown, 2=deny
- Custom policy JSON file (allow/deny list of categories)
- --allow-unknown flag for permissive mode

## Scope (Out)

- Full PyPI license lookup (no network calls — offline-only by design)
- Transitive dependency resolution (only direct declared deps)
- SBOM (SPDX/CycloneDX) generation
- HTML/pretty terminal output (text + JSON only)
- Compatibility with non-Python projects (npm, cargo, go.mod)

## User Stories

- _As a <user>, I want <action>, so that <value>_ — _to be elaborated_


---

## Sign-off

- [ ] **PM**: Pending
