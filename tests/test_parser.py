"""Tests for requirements.txt / pyproject.toml parsers."""
from liccheck.parser import (
    collect_deps,
    parse_pyproject_toml,
    parse_requirements_txt,
)


class TestParseRequirementsTxt:
    def test_simple_list(self):
        text = "requests>=2.0\nclick==8.0\n"
        assert parse_requirements_txt(text) == ["requests", "click"]

    def test_comments_and_blanks(self):
        text = "# top\n\nrequests>=2.0\n  # inline comment\nflask\n"
        assert parse_requirements_txt(text) == ["requests", "flask"]

    def test_extras_and_markers(self):
        text = "uvicorn[standard]>=0.20 ; python_version >= '3.8'\n"
        assert parse_requirements_txt(text) == ["uvicorn"]

    def test_no_match_lines_are_skipped(self):
        text = "-r base.txt\nrequests\n"
        # "-r base.txt" starts with -, parser skips it
        assert parse_requirements_txt(text) == ["requests"]


class TestParsePyprojectToml:
    def test_pep621_dependencies(self):
        text = """
[project]
name = "demo"
version = "0.1.0"
dependencies = [
  "requests>=2.0",
  "click>=8.0",
]
"""
        assert parse_pyproject_toml(text) == ["requests", "click"]

    def test_poetry_block(self):
        text = """
[tool.poetry]
name = "demo"

[tool.poetry.dependencies]
python = "^3.10"
requests = "^2.28"
flask = "^2.0"
"""
        names = parse_pyproject_toml(text)
        assert "python" not in names  # python is filtered out
        assert "requests" in names
        assert "flask" in names

    def test_empty(self):
        text = "[project]\nname='x'\n"
        assert parse_pyproject_toml(text) == []


class TestCollectDeps:
    def test_collects_both_files(self, tmp_path):
        (tmp_path / "pyproject.toml").write_text(
            '[project]\nname="x"\ndependencies=["requests"]\n'
        )
        (tmp_path / "requirements.txt").write_text("click>=8.0\n")
        names = collect_deps(tmp_path)
        assert set(names) == {"requests", "click"}

    def test_dedupes(self, tmp_path):
        (tmp_path / "pyproject.toml").write_text(
            '[project]\nname="x"\ndependencies=["requests"]\n'
        )
        (tmp_path / "requirements.txt").write_text("requests\n")
        names = collect_deps(tmp_path)
        assert names.count("requests") == 1
