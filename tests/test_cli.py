"""End-to-end CLI test."""
import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "src"
ENV = {**os.environ, "PYTHONPATH": str(SRC)}


PYPROJECT = """\
[project]
name = "demo"
version = "0.1.0"
dependencies = ["requests", "click", "totally-unknown-pkg-zzz"]
"""


def _run(args, cwd):
    return subprocess.run(
        [sys.executable, "-m", "liccheck.cli"] + args,
        cwd=cwd,
        capture_output=True,
        text=True,
        env=ENV,
    )


class TestCLI:
    def test_clean_exit(self, tmp_path):
        (tmp_path / "pyproject.toml").write_text(PYPROJECT)
        r = _run([str(tmp_path)], tmp_path)
        # requests + click are allow; unknown is exit 1
        assert r.returncode == 1
        assert "requests" in r.stdout

    def test_allow_unknown_exits_0(self, tmp_path):
        (tmp_path / "pyproject.toml").write_text(PYPROJECT)
        r = _run([str(tmp_path), "--allow-unknown"], tmp_path)
        assert r.returncode == 0

    def test_json_output(self, tmp_path):
        (tmp_path / "pyproject.toml").write_text(PYPROJECT)
        r = _run([str(tmp_path), "--json", "--allow-unknown"], tmp_path)
        assert r.returncode == 0
        import json as _json
        data = _json.loads(r.stdout)
        assert "summary" in data
        assert "findings" in data
        assert data["summary"]["allow"] == 2

    def test_quiet_suppresses_output(self, tmp_path):
        (tmp_path / "pyproject.toml").write_text(PYPROJECT)
        r = _run([str(tmp_path), "--allow-unknown", "--quiet"], tmp_path)
        assert r.returncode == 0
        assert r.stdout == ""

    def test_missing_path_returns_2(self, tmp_path):
        r = _run([str(tmp_path / "does-not-exist")], tmp_path)
        assert r.returncode == 2

    def test_version(self):
        r = subprocess.run(
            [sys.executable, "-m", "liccheck.cli", "--version"],
            capture_output=True,
            text=True,
            env=ENV,
        )
        assert r.returncode == 0
        assert "0.1.0" in r.stdout
