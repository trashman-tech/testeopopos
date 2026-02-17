"""Compatibility module kept for legacy scripts.

Prefer importing from ``posture_ai`` package.
"""

from __future__ import annotations

from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent
SRC = ROOT / "src"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

from posture_ai.features import get_angle, get_length, get_params, landmark_vector  # noqa: E402
from posture_ai.app import run_live_prediction  # noqa: E402
from posture_ai.config import AppConfig  # noqa: E402


def obtener_vector_para_modelo(results, threshold: float = 0.5):
    _ = threshold
    return landmark_vector(results)


def show_prediction(cap, pose, model):
    raise NotImplementedError(
        "show_prediction() legacy signature was removed. Use posture_ai.run_live_prediction(AppConfig(...)) instead."
    )
