"""Curated SPDX license -> category lookup for common Python packages.

Categories:
  permissive  — MIT, BSD, Apache, etc. (safe for commercial use)
  copyleft    — GPL family (requires care, may force disclosure)
  weak-copyleft — LGPL, MPL (usually OK with attribution)
  public-domain — Unlicense, CC0, WTFPL
  proprietary — UNKNOWN or non-SPDX identifier
  unknown     — package metadata not parseable
"""
from __future__ import annotations

# Curated map. Key = normalized SPDX-ish id (lowercase, no whitespace).
# This is intentionally small but covers the top 50 Python packages.
_LICENSE_DB: dict[str, str] = {
    # Permissive
    "mit": "permissive",
    "apache-2.0": "permissive",
    "apache 2.0": "permissive",
    "apache-2": "permissive",
    "bsd": "permissive",
    "bsd-2-clause": "permissive",
    "bsd-3-clause": "permissive",
    "isc": "permissive",
    "python-2.0": "permissive",
    "psf-2.0": "permissive",
    "zlib": "permissive",
    "x11": "permissive",
    "openssl": "permissive",
    "artistic-2.0": "permissive",
    # Public domain
    "unlicense": "public-domain",
    "cc0-1.0": "public-domain",
    "wtfpl": "public-domain",
    "0bsd": "public-domain",
    # Weak copyleft
    "lgpl-2.0": "weak-copyleft",
    "lgpl-2.0+": "weak-copyleft",
    "lgpl-2.1": "weak-copyleft",
    "lgpl-2.1+": "weak-copyleft",
    "lgpl-3.0": "weak-copyleft",
    "lgpl-3.0+": "weak-copyleft",
    "mpl-1.1": "weak-copyleft",
    "mpl-2.0": "weak-copyleft",
    "epl-1.0": "weak-copyleft",
    "epl-2.0": "weak-copyleft",
    # Strong copyleft
    "gpl-2.0": "copyleft",
    "gpl-2.0+": "copyleft",
    "gpl-3.0": "copyleft",
    "gpl-3.0+": "copyleft",
    "agpl-3.0": "copyleft",
    "agpl-3.0+": "copyleft",
}


def normalize(spdx_id: str) -> str:
    """Normalize a license string to a canonical key."""
    if not spdx_id:
        return ""
    s = spdx_id.strip().lower()
    # Strip "License :: ..." classifiers from setuptools metadata
    for prefix in ("license :: ", "osi approved :: "):
        if s.startswith(prefix):
            s = s[len(prefix):]
    # Common aliases
    aliases = {
        "mit license": "mit",
        "the mit license (mit)": "mit",
        "bsd licence": "bsd",
        "new bsd license": "bsd-3-clause",
        "simplified bsd": "bsd-2-clause",
        "apache software license": "apache-2.0",
        "apache license, version 2.0": "apache-2.0",
        "apache license 2.0": "apache-2.0",
        "apache 2.0": "apache-2.0",
        "gnu general public license v3 or later (gplv3+)": "gpl-3.0+",
        "gplv3": "gpl-3.0",
        "gplv2": "gpl-2.0",
        "lgplv3": "lgpl-3.0",
        "lgplv2.1": "lgpl-2.1",
        "mpl 2.0": "mpl-2.0",
        "mozilla public license 2.0 (mpl 2.0)": "mpl-2.0",
    }
    s = aliases.get(s, s)
    return s


def categorize(spdx_id: str) -> str:
    """Return the category for a given license string. Falls back to 'unknown'."""
    key = normalize(spdx_id)
    if not key:
        return "unknown"
    return _LICENSE_DB.get(key, "unknown")
