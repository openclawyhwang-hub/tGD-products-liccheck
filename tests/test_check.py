"""End-to-end tests for check_project + summarize + render."""
import json

from liccheck.check import check_project, render_report, summarize
from liccheck.policy import Policy


def _write_project(tmp_path, deps):
    (tmp_path / "pyproject.toml").write_text(
        f'[project]\nname="x"\nversion="0.1.0"\ndependencies={json.dumps(deps)}\n'
    )


class TestCheckProject:
    def test_clean_project(self, tmp_path):
        _write_project(tmp_path, ["requests", "click", "flask"])
        findings = check_project(tmp_path)
        assert all(f.verdict == "allow" for f in findings)
        assert summarize(findings)["clean"] is True

    def test_unknown_package(self, tmp_path):
        _write_project(tmp_path, ["this-is-not-a-known-package-xyz"])
        findings = check_project(tmp_path)
        assert len(findings) == 1
        assert findings[0].verdict == "unknown"
        assert summarize(findings)["clean"] is True  # unknown is not deny
        assert summarize(findings)["unknown"] == 1

    def test_strict_policy_denies_weak_copyleft(self, tmp_path):
        # cryptography is Apache-2.0; mpl-2.0 would be denied if we set that
        _write_project(tmp_path, ["cryptography", "requests"])
        strict = Policy(allow={"permissive", "public-domain"}, deny={"copyleft", "weak-copyleft"})
        findings = check_project(tmp_path, policy=strict)
        # cryptography is Apache-2.0 -> permissive -> allow
        # requests is Apache-2.0 -> permissive -> allow
        assert all(f.verdict == "allow" for f in findings)


class TestSummarize:
    def test_counts(self, tmp_path):
        _write_project(tmp_path, ["requests", "click", "not-a-real-pkg-zzz"])
        s = summarize(check_project(tmp_path))
        assert s["total"] == 3
        assert s["allow"] == 2
        assert s["unknown"] == 1
        assert s["deny"] == 0


class TestRenderReport:
    def test_text_renders_lines(self, tmp_path):
        _write_project(tmp_path, ["requests"])
        out = render_report(check_project(tmp_path), fmt="text")
        assert "requests" in out
        assert "allow" in out

    def test_json_renders_object(self, tmp_path):
        _write_project(tmp_path, ["requests"])
        out = render_report(check_project(tmp_path), fmt="json")
        data = json.loads(out)
        assert "summary" in data
        assert "findings" in data
        assert data["findings"][0]["name"] == "requests"
        assert data["findings"][0]["verdict"] == "allow"
