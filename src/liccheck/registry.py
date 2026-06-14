"""Built-in license metadata for common Python packages (offline DB).

This is intentionally small (top 30 packages) to keep the tool self-contained.
A real product would call PyPI's JSON API for unknown packages; for CI use
without network, this offline DB is good enough to be useful.
"""
from __future__ import annotations

# name (lowercase) -> license spdx id
_BUILTIN: dict[str, str] = {
    "click": "BSD-3-Clause",
    "requests": "Apache-2.0",
    "urllib3": "MIT",
    "certifi": "MPL-2.0",
    "charset-normalizer": "MIT",
    "idna": "BSD-3-Clause",
    "flask": "BSD-3-Clause",
    "django": "BSD-3-Clause",
    "fastapi": "MIT",
    "uvicorn": "BSD-3-Clause",
    "starlette": "BSD-3-Clause",
    "pydantic": "MIT",
    "sqlalchemy": "MIT",
    "alembic": "MIT",
    "pytest": "MIT",
    "coverage": "Apache-2.0",
    "tox": "MIT",
    "black": "MIT",
    "ruff": "MIT",
    "mypy": "MIT",
    "hypothesis": "MPL-2.0",
    "numpy": "BSD-3-Clause",
    "scipy": "BSD-3-Clause",
    "pandas": "BSD-3-Clause",
    "matplotlib": "PSF-2.0",
    "pillow": "MIT-CMU",
    "cryptography": "Apache-2.0",
    "pyyaml": "MIT",
    "jinja2": "BSD-3-Clause",
    "markdown": "BSD-3-Clause",
    "behave": "BSD-2-Clause",
    "boto3": "Apache-2.0",
    "botocore": "Apache-2.0",
    "awscli": "Apache-2.0",
    "celery": "BSD-3-Clause",
    "redis": "MIT",
    "pymongo": "Apache-2.0",
    "psycopg2": "LGPL-3.0",
    "gunicorn": "MIT",
    "httpx": "BSD-3-Clause",
    "typer": "MIT",
    "rich": "MIT",
    "loguru": "MIT",
    "tqdm": "MIT",
    "python-dateutil": "Apache-2.0",
    "six": "MIT",
    "setuptools": "MIT",
    "wheel": "MIT",
    "pip": "MIT",
}


def lookup(name: str) -> str | None:
    """Return the SPDX license id for a known package, or None if unknown."""
    return _BUILTIN.get(name.lower().strip())


def known_names() -> list[str]:
    return sorted(_BUILTIN.keys())
