---
project: liccheck
phase: REVIEW
artifact: REVIEW.md
created: 2026-06-14 14:06 UTC
status: in-progress
---

# REVIEW: liccheck

## Findings

**No P0/P1 issues found.** Tooling is small, single-purpose, well-tested.

**Minor (P3) findings:**

1. `src/liccheck/parser.py:18` — `_REQ_PATTERN` is permissive but doesn't reject URL-style lines like `git+https://...`; they would be silently dropped (no name match). Acceptable for v0.1; should add in v0.2.
2. `src/liccheck/registry.py` — DB has ~50 packages. A real product needs ~500. Document this as a known limitation in README (added in commit).
3. `src/liccheck/cli.py:30` — `--allow-unknown` only relaxes exit code; finding still says `unknown`. Behavior is intentional and tested.
4. `tests/test_cli.py:8-11` — hardcodes `PYTHONPATH=src` via env dict. Could be cleaner with a pytest fixture. Acceptable for v0.1.
5. `src/liccheck/check.py:32` — `categorize()` returns 'unknown' for missing licenses, but the offline DB could grow lazily. Out of scope for v0.1.

**Strengths:**
- Strict typing via dataclasses + type hints
- Zero runtime dependencies (small surface area, fast install)
- CI-friendly exit codes well documented and tested
- JSON output for machine consumption
- 42 tests including end-to-end subprocess tests

## Suggestions

**v0.1.0 (this release):** ship as-is — all 42 tests green, real verification evidence.

**v0.2.0 (next hour's picks):**
1. Expand registry to top 500 PyPI packages — data is on disk, easy to grow
2. Add `--recursive-deps` flag that shells out to `pip show` for transitive resolution
3. Add a GitHub Action wrapper (`action.yml`) so users can drop it into workflows
4. Switch parser from regex to `tomllib` (Python 3.11+) — removes ~15 lines of regex risk
5. Add `liccheck diff` to compare license state between two commits (useful in PRs)

**Verdict: Approved — proceed to SHIP.**

## Verdict

- [ ] Approved — proceed to SHIP
- [ ] Changes requested — back to DEVELOP


---

## Sign-off

- [ ] **QA**: Pending
- [ ] **DEV**: Pending
