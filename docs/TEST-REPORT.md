---
project: liccheck
phase: VERIFY
artifact: TEST-REPORT.md
created: 2026-06-14 14:06 UTC
status: in-progress
---

# TEST-REPORT: liccheck

## Test Command

```
PYTHONPATH=src python3 -m pytest -v
```

## Result

✅ PASS — **42 passed / 0 failed**

## Output (excerpt)

```
============================= test session starts ==============================
platform darwin -- Python 3.11.15, pytest-9.0.3, pluggy-1.6.0
rootdir: /Users/elon/tGD-products/liccheck
configfile: pyproject.toml
plugins: anyio-4.12.1, cov-7.1.0, langsmith-0.8.9
collected 42 items

tests/test_check.py::TestCheckProject::test_clean_project PASSED         [  2%]
tests/test_check.py::TestCheckProject::test_unknown_package PASSED       [  4%]
tests/test_check.py::TestCheckProject::test_strict_policy_denies_weak_copyleft PASSED [  7%]
tests/test_check.py::TestSummarize::test_counts PASSED                   [  9%]
tests/test_check.py::TestRenderReport::test_text_renders_lines PASSED    [ 11%]
tests/test_check.py::TestRenderReport::test_json_renders_object PASSED   [ 14%]
tests/test_cli.py::TestCLI::test_clean_exit PASSED                       [ 16%]
tests/test_cli.py::TestCLI::test_allow_unknown_exits_0 PASSED            [ 19%]
tests/test_cli.py::TestCLI::test_json_output PASSED                      [ 21%]
tests/test_cli.py::TestCLI::test_quiet_suppresses_output PASSED          [ 23%]
tests/test_cli.py::TestCLI::test_missing_path_returns_2 PASSED           [ 26%]
tests/test_cli.py::TestCLI::test_version PASSED                          [ 28%]
tests/test_licenses.py::TestNormalize::test_lowercase_and_strip PASSED   [ 30%]
tests/test_licenses.py::TestNormalize::test_alias_mit_license PASSED     [ 33%]
tests/test_licenses.py::TestNormalize::test_alias_apache PASSED          [ 35%]
tests/test_licenses.py::TestNormalize::test_alias_gpl PASSED             [ 38%]
tests/test_licenses.py::TestNormalize::test_empty PASSED                 [ 40%]
tests/test_licenses.py::TestNormalize::test_classifier_prefix_stripped PASSED [ 42%]
tests/test_licenses.py::TestCategorize::test_known_permissive PASSED     [ 45%]
tests/test_licenses.py::TestCategorize::test_known_copyleft PASSED        [ 47%]
tests/test_licenses.py::TestCategorize::test_known_weak_copyleft PASSED  [ 50%]
tests/test_licenses.py::TestCategorize::test_known_public_domain PASSED   [ 52%]
tests/test_licenses.py::TestCategorize::test_unknown_returns_unknown PASSED [ 54%]
tests/test_licenses.py::TestCategorize::test_empty_returns_unknown PASSED [ 57%]
tests/test_parser.py::TestParseRequirementsTxt::test_simple_list PASSED  [ 59%]
tests/test_parser.py::TestParseRequirementsTxt::test_comments_and_blanks PASSED [ 61%]
tests/test_parser.py::TestParseRequirementsTxt::test_extras_and_markers PASSED [ 64%]
tests/test_parser.py::TestParseRequirementsTxt::test_no_match_lines_are_skipped PASSED [ 66%]
tests/test_parser.py::TestParsePyprojectToml::test_pep621_dependencies PASSED [ 69%]
tests/test_parser.py::TestParsePyprojectToml::test_poetry_block PASSED    [ 71%]
tests/test_parser.py::TestParsePyprojectToml::test_empty PASSED           [ 73%]
tests/test_parser.py::TestCollectDeps::test_collects_both_files PASSED   [ 76%]
tests/test_parser.py::TestCollectDeps::test_dedupes PASSED               [ 78%]
tests/test_policy.py::TestPolicy::test_default_allows_permissive PASSED   [ 80%]
tests/test_policy.py::TestPolicy::test_default_denies_copyleft PASSED     [ 83%]
tests/test_policy.py::TestPolicy::test_unknown_is_unknown PASSED         [ 85%]
tests/test_policy.py::TestPolicy::test_from_file PASSED                  [ 88%]
tests/test_policy.py::TestPolicy::test_from_missing_file_returns_default PASSED [ 90%]
tests/test_registry.py::TestRegistry::test_known_packages PASSED          [ 92%]
tests/test_registry.py::TestRegistry::test_case_insensitive PASSED       [ 95%]
tests/test_registry.py::TestRegistry::test_unknown_returns_none PASSED   [ 97%]
tests/test_registry.py::TestRegistry::test_known_names_count PASSED      [100%]

============================== 42 passed in 0.16s ==============================
```

## Evidence-Driven Mandate

> "If a test wasn't run, it didn't pass." — Every assertion below must reference
> a real command exit code, not a claim.


---

## Sign-off

- [ ] **QA**: Pending
