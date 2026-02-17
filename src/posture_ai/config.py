from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True, slots=True)
class AppConfig:
    """Runtime configuration for live posture inference."""

    model_path: Path = Path("Model_v3.keras")
    camera_index: int = 0
    min_detection_confidence: float = 0.5
    min_tracking_confidence: float = 0.5


DEFAULT_LABELS: tuple[str, ...] = (
    "Alinea tus pies a la anchura de hombros",
    "Las manos deben estar mas anchas que las piernas",
    "Inclina menos tu espalda",
    "Alinea hombros con munecas",
)
