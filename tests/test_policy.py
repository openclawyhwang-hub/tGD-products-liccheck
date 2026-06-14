"""Tests for the policy module."""
from liccheck.policy import Policy


class TestPolicy:
    def test_default_allows_permissive(self):
        p = Policy()
        assert p.classify("permissive") == "allow"
        assert p.classify("public-domain") == "allow"
        assert p.classify("weak-copyleft") == "allow"

    def test_default_denies_copyleft(self):
        p = Policy()
        assert p.classify("copyleft") == "deny"

    def test_unknown_is_unknown(self):
        p = Policy()
        assert p.classify("totally-made-up") == "unknown"

    def test_from_file(self, tmp_path):
        policy_file = tmp_path / "policy.json"
        policy_file.write_text('{"allow": ["permissive"], "deny": ["copyleft", "unknown"]}')
        p = Policy.from_file(policy_file)
        assert p.classify("permissive") == "allow"
        assert p.classify("copyleft") == "deny"
        assert p.classify("unknown") == "deny"

    def test_from_missing_file_returns_default(self, tmp_path):
        p = Policy.from_file(tmp_path / "nope.json")
        assert p.classify("permissive") == "allow"
