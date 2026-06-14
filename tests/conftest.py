"""Shared pytest config — add src/ to sys.path so tests can import the package."""
import sys
from pathlib import Path

# Tests can be run from repo root with `pytest`; this avoids needing an install step.
ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "src"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))
