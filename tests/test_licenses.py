"""Tests for license normalization + categorization."""
from liccheck.licenses import categorize, normalize


class TestNormalize:
    def test_lowercase_and_strip(self):
        assert normalize("  MIT  ") == "mit"

    def test_alias_mit_license(self):
        assert normalize("MIT License") == "mit"
        assert normalize("The MIT License (MIT)") == "mit"

    def test_alias_apache(self):
        assert normalize("Apache License 2.0") == "apache-2.0"
        assert normalize("Apache 2.0") == "apache-2.0"

    def test_alias_gpl(self):
        assert normalize("GPLv3") == "gpl-3.0"
        assert normalize("GPLv2") == "gpl-2.0"

    def test_empty(self):
        assert normalize("") == ""
        assert normalize(None) == ""  # type: ignore[arg-type]

    def test_classifier_prefix_stripped(self):
        # Both "License :: " and "OSI Approved :: " get stripped,
        # then "mit license" matches the alias and normalizes to "mit".
        assert normalize("License :: OSI Approved :: MIT License") == "mit"


class TestCategorize:
    def test_known_permissive(self):
        assert categorize("MIT") == "permissive"
        assert categorize("Apache-2.0") == "permissive"
        assert categorize("BSD-3-Clause") == "permissive"
        assert categorize("ISC") == "permissive"

    def test_known_copyleft(self):
        assert categorize("GPL-3.0") == "copyleft"
        assert categorize("GPL-2.0") == "copyleft"
        assert categorize("AGPL-3.0") == "copyleft"

    def test_known_weak_copyleft(self):
        assert categorize("LGPL-2.1") == "weak-copyleft"
        assert categorize("LGPL-3.0") == "weak-copyleft"
        assert categorize("MPL-2.0") == "weak-copyleft"

    def test_known_public_domain(self):
        assert categorize("Unlicense") == "public-domain"
        assert categorize("CC0-1.0") == "public-domain"

    def test_unknown_returns_unknown(self):
        assert categorize("TotallyMadeUpLicense-9.9") == "unknown"

    def test_empty_returns_unknown(self):
        assert categorize("") == "unknown"
