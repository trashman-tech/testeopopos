from __future__ import annotations

import argparse
from pathlib import Path

from posture_ai.config import AppConfig


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Real-time posture feedback with MediaPipe + TensorFlow"
    )
    parser.add_argument(
        "--model",
        type=Path,
        default=Path("Model_v3.keras"),
        help="Path to keras model",
    )
    parser.add_argument(
        "--camera-index", type=int, default=0, help="Camera device index"
    )
    parser.add_argument("--min-detection", type=float, default=0.5)
    parser.add_argument("--min-tracking", type=float, default=0.5)
    return parser


def main() -> None:
    args = build_parser().parse_args()
    config = AppConfig(
        model_path=args.model,
        camera_index=args.camera_index,
        min_detection_confidence=args.min_detection,
        min_tracking_confidence=args.min_tracking,
    )

    try:
        from posture_ai.app import run_live_prediction

        run_live_prediction(config)
    except FileNotFoundError as exc:
        print(f"[ERROR] {exc}")
        print(
            "Consejo: verifica que el archivo del modelo exista, por ejemplo: "
            "--model Model_v3.keras"
        )
        raise SystemExit(2) from exc
    except RuntimeError as exc:
        print(f"[ERROR] {exc}")
        print(
            "Consejo: revisa el índice de cámara (0, 1, 2...) y permisos de webcam."
        )
        raise SystemExit(3) from exc
    except Exception as exc:  # fallback útil para usuarios finales
        print(f"[ERROR] Fallo inesperado: {exc}")
        raise SystemExit(1) from exc


if __name__ == "__main__":
    main()
