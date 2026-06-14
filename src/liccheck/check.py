"""Core check logic — given a project dir, return per-package verdicts."""
from __future__ import annotations

import json
from dataclasses import dataclass
from pathlib import Path

from .licenses import categorize
from .parser import collect_deps
from .policy import DEFAULT_ALLOW, DEFAULT_DENY, Policy
from .registry import lookup


@dataclass
class Finding:
    name: str
    license: str | None
    category: str
    verdict: str  # "allow" | "deny" | "unknown"

    def to_dict(self) -> dict:
        return {
            "name": self.name,
            "license": self.license,
            "category": self.category,
            "verdict": self.verdict,
        }


def check_project(
    project_dir: str | Path,
    policy: Policy | None = None,
) -> list[Finding]:
    """Return findings for every declared dependency of ``project_dir``."""
    policy = policy or Policy()
    deps = collect_deps(project_dir)
    findings: list[Finding] = []
    for name in deps:
        lic = lookup(name)
        if lic is None:
            findings.append(
                Finding(name=name, license=None, category="unknown", verdict="unknown")
            )
            continue
        cat = categorize(lic)
        verdict = policy.classify(cat)
        findings.append(Finding(name=name, license=lic, category=cat, verdict=verdict))
    return findings


def summarize(findings: list[Finding]) -> dict:
    """Compute aggregate stats over a list of findings."""
    allow = sum(1 for f in findings if f.verdict == "allow")
    deny = sum(1 for f in findings if f.verdict == "deny")
    unknown = sum(1 for f in findings if f.verdict == "unknown")
    return {
        "total": len(findings),
        "allow": allow,
        "deny": deny,
        "unknown": unknown,
        "clean": deny == 0,
    }


def render_report(
    findings: list[Finding],
    fmt: str = "text",
    summary: dict | None = None,
) -> str:
    """Render findings as text or JSON."""
    if fmt == "json":
        payload = {
            "summary": summary or summarize(findings),
            "findings": [f.to_dict() for f in findings],
        }
        return json.dumps(payload, indent=2)
    # text
    lines = []
    for f in findings:
        marker = {"allow": "✓", "deny": "✗", "unknown": "?"}[f.verdict]
        lic = f.license or "(unknown)"
        lines.append(f"  {marker} {f.name:30s} {lic:20s} {f.category:14s} {f.verdict}")
    if summary:
        lines.append("")
        lines.append(
            f"  {summary['allow']} allow, {summary['deny']} deny, "
            f"{summary['unknown']} unknown  (clean={summary['clean']})"
        )
    return "\n".join(lines)
