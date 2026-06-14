---
project: liccheck
phase: PLAN
artifact: TASKS.md
created: 2026-06-14 14:06 UTC
status: in-progress
---

# TASKS: liccheck

## Tasks

### T1: Project skeleton (pyproject.toml, src/ layout, git init, .gitignore)

- **Verify**: python3 -c 'import liccheck' succeeds with PYTHONPATH=src

### T2: licenses.py: normalize() + categorize() with SPDX map

- **Verify**: pytest tests/test_licenses.py — 12 tests pass

### T3: parser.py: requirements.txt + PEP 621 + poetry parsers + collect_deps

- **Verify**: pytest tests/test_parser.py — 9 tests pass

### T4: policy.py: allow/deny Policy dataclass + from_file + classify

- **Verify**: pytest tests/test_policy.py — 5 tests pass

### T5: registry.py: offline license DB of ~50 packages + lookup + known_names

- **Verify**: pytest tests/test_registry.py — 4 tests pass

### T6: check.py: Finding dataclass + check_project + summarize + render_report

- **Verify**: pytest tests/test_check.py — 6 tests pass

### T7: cli.py: argparse + exit codes + --json/--quiet/--allow-unknown/--policy/--version

- **Verify**: pytest tests/test_cli.py — 6 tests pass; liccheck --version prints 0.1.0

### T8: Full test suite green

- **Verify**: PYTHONPATH=src python3 -m pytest -q — 42 passed, 0 failed, exit 0

### T9: End-to-end smoke test on this project and on sibling gitempty

- **Verify**: liccheck . --allow-unknown exits 0 with >=1 finding displayed

### T10: README, .gitignore, commit + push to GitHub

- **Verify**: git log --oneline shows commit; gh repo create + git push succeed



---

## Sign-off

- [ ] **DEV**: Pending
