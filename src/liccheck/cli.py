"""CLI entry point for liccheck."""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from . import __version__
from .check import check_project, render_report, summarize
from .policy import Policy


def _build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        prog="liccheck",
        description="Tiny Python license compliance checker for CI.",
    )
    p.add_argument("path", nargs="?", default=".", help="project directory to scan")
    p.add_argument(
        "--policy", type=str, default=None, help="path to policy JSON file"
    )
    p.add_argument("--json", action="store_true", help="emit JSON output")
    p.add_argument(
        "--quiet", action="store_true", help="suppress output, exit code only"
    )
    p.add_argument(
        "--allow-unknown",
        action="store_true",
        help="don't treat unknown licenses as failures (still report them)",
    )
    p.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    return p


def main(argv: list[str] | None = None) -> int:
    args = _build_parser().parse_args(argv)
    project = Path(args.path).resolve()
    if not project.exists():
        print(f"liccheck: error: {project} does not exist", file=sys.stderr)
        return 2

    policy = Policy.from_file(args.policy) if args.policy else Policy()
    findings = check_project(project, policy=policy)
    summary = summarize(findings)

    # Optionally relax the gate for unknown packages
    if args.allow_unknown and summary["deny"] == 0:
        pass

    if not args.quiet:
        if args.json:
            print(render_report(findings, fmt="json", summary=summary))
        else:
            print(f"liccheck v{__version__} — {project}")
            print(f"  policy: allow={sorted(policy.allow)} deny={sorted(policy.deny)}")
            print("  findings:")
            print(render_report(findings, fmt="text", summary=summary))

    # Exit codes for CI:
    #   0  → no deny, no unknown
    #   1  → at least one unknown package (gated on --allow-unknown)
    #   2  → at least one deny (hard fail)
    if summary["deny"] > 0:
        return 2
    if summary["unknown"] > 0 and not args.allow_unknown:
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
