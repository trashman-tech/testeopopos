from __future__ import annotations

from importlib import import_module


def _raise_mediapipe_layout_error() -> None:
    raise RuntimeError(
        "La instalación actual de MediaPipe no incluye `mediapipe.solutions` (Pose API clásica). "
        "Este proyecto requiere Python 3.10-3.12 con una build de MediaPipe compatible. "
        "Recomendado: crear venv con Python 3.12 e instalar requirements.txt."
    )


def get_pose_module():
    """Return MediaPipe pose module from the classic Solutions API."""
    try:
        return import_module("mediapipe.solutions.pose")
    except Exception:
        _raise_mediapipe_layout_error()


def get_drawing_utils():
    """Return MediaPipe drawing utils from the classic Solutions API."""
    try:
        return import_module("mediapipe.solutions.drawing_utils")
    except Exception:
        _raise_mediapipe_layout_error()
