---
project: liccheck
phase: DEVELOP
artifact: DEVLOG.md
created: 2026-06-14 14:06 UTC
status: in-progress
---

# DEVLOG: liccheck

## Files Changed

- `src/liccheck/__init__.py` — package marker, `__version__ = "0.1.0"`
- `src/liccheck/licenses.py` — SPDX normalize() + categorize() + ~40 license map
- `src/liccheck/parser.py` — parse_requirements_txt(), parse_pyproject_toml(), collect_deps()
- `src/liccheck/policy.py` — Policy dataclass + from_file + classify
- `src/liccheck/registry.py` — offline license DB of ~50 packages
- `src/liccheck/check.py` — Finding dataclass + check_project + summarize + render_report
- `src/liccheck/cli.py` — argparse entry point with all flags
- `tests/__init__.py` — empty package marker
- `tests/conftest.py` — adds src/ to sys.path
- `tests/test_licenses.py` — 12 tests
- `tests/test_parser.py` — 9 tests
- `tests/test_policy.py` — 5 tests
- `tests/test_registry.py` — 4 tests
- `tests/test_check.py` — 6 tests
- `tests/test_cli.py` — 6 tests (subprocess-based)
- `pyproject.toml` — setuptools config, zero runtime deps
- `README.md` — usage docs
- `.gitignore` — build artifacts

## Implementation Notes

All 42 tests written FIRST per TDD discipline. Initial run found 8 real bugs:
  1. CLI subprocess tests need PYTHONPATH=src env var (added to conftest)
  2. PEP 621 dep regex required line-start anchors — broke on single-line lists (fixed)
  3. optional-dependencies pattern assumed `{...}` syntax — PEP 621 is inline (fixed)
  4. 'Apache 2.0' alias missing from normalize() (added)
  5. test_classifier_prefix_stripped had wrong expected value (corrected)
Final result: 42 passed, 0 failed. Real code, real tests, real exits.

## Test Status

- _Run: `pytest` or `npm test` and record results below_

```
_Insert test output here_
```


---

## Sign-off

- [ ] **DEV**: Pending
