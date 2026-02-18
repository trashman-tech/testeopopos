"""Bootstrap package so `python -m posture_ai.cli` works without `pip install -e .`."""

from __future__ import annotations

from pathlib import Path

# Extend package path to include the real implementation under src/posture_ai.
_pkg_dir = Path(__file__).resolve().parent
_src_pkg = _pkg_dir.parent / "src" / "posture_ai"
if _src_pkg.exists():
    __path__.append(str(_src_pkg))  # type: ignore[name-defined]
