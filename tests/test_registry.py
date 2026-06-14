"""Tests for the registry (offline license DB)."""
from liccheck.registry import known_names, lookup


class TestRegistry:
    def test_known_packages(self):
        assert lookup("requests") == "Apache-2.0"
        assert lookup("click") == "BSD-3-Clause"
        assert lookup("flask") == "BSD-3-Clause"
        assert lookup("numpy") == "BSD-3-Clause"

    def test_case_insensitive(self):
        assert lookup("REQUESTS") == "Apache-2.0"
        assert lookup("  Flask  ") == "BSD-3-Clause"

    def test_unknown_returns_none(self):
        assert lookup("totally-not-a-real-package-xyz") is None

    def test_known_names_count(self):
        assert len(known_names()) >= 30
