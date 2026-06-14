"""Policy file: allow/deny license categories for compliance checking."""
from __future__ import annotations

import json
from dataclasses import dataclass, field
from pathlib import Path

# Built-in defaults — permissive commercial use.
DEFAULT_ALLOW: set[str] = {"permissive", "public-domain", "weak-copyleft"}
DEFAULT_DENY: set[str] = {"copyleft"}


@dataclass
class Policy:
    allow: set[str] = field(default_factory=lambda: set(DEFAULT_ALLOW))
    deny: set[str] = field(default_factory=lambda: set(DEFAULT_DENY))

    def classify(self, category: str) -> str:
        """Return 'allow', 'deny', or 'unknown' for a license category."""
        if category in self.deny:
            return "deny"
        if category in self.allow:
            return "allow"
        return "unknown"

    @classmethod
    def from_file(cls, path: str | Path) -> "Policy":
        p = Path(path)
        if not p.exists():
            return cls()
        data = json.loads(p.read_text(encoding="utf-8"))
        return cls(
            allow=set(data.get("allow", DEFAULT_ALLOW)),
            deny=set(data.get("deny", DEFAULT_DENY)),
        )

    def to_dict(self) -> dict:
        return {"allow": sorted(self.allow), "deny": sorted(self.deny)}
