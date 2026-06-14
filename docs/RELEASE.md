---
project: liccheck
phase: SHIP
artifact: RELEASE.md
created: 2026-06-14 14:06 UTC
status: in-progress
---

# RELEASE: liccheck v0.1.0

## Version

`v0.1.0`

## Release Notes

## v0.1.0 — Initial release

**What's in:**
- Zero-dependency Python CLI for license compliance
- Parses `pyproject.toml` (PEP 621 + poetry) and `requirements.txt`
- Offline license DB of ~50 common Python packages
- SPDX normalization with alias map (Apache 2.0, MIT License, GPLv3, ...)
- Categorization: permissive / copyleft / weak-copyleft / public-domain / unknown
- CI-friendly exit codes: 0=clean, 1=unknown, 2=deny
- Custom policy JSON file support
- JSON + text output modes
- `--allow-unknown`, `--quiet`, `--policy`, `--json`, `--version` flags

**Evidence:** 42/42 tests pass via `PYTHONPATH=src python3 -m pytest -v` (real exit code 0).

**Installation:**
```bash
pip install liccheck
```

**Ping:** @openclawyhwang-hub — repo at https://github.com/openclawyhwang-hub/tGD-products/liccheck

**Rollback plan:** No prior version exists; v0.1.0 is the genesis release. To remove: `pip uninstall liccheck`.

## Sign-off Gate

- [ ] **PM**: All PRD acceptance criteria met
- [ ] **QA**: TEST-REPORT shows green
- [ ] **DEV**: REVIEW sign-offs complete
- [ ] **PM**: Final ship approval

## Rollback Plan

_To be filled before tagging_


---

## Sign-off

- [ ] **PM**: Pending
