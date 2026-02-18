from __future__ import annotations

from pathlib import Path

import cv2
import numpy as np
import tensorflow as tf

from posture_ai.config import AppConfig
from posture_ai.features import landmark_vector
from posture_ai.feedback import label_final_results
from posture_ai.mp_compat import get_pose_module
from posture_ai.speech import SpeechEngine
from posture_ai.vision import process_frame


def load_model(model_path: Path):
    if not model_path.exists():
        raise FileNotFoundError(f"Model file not found: {model_path}")
    return tf.keras.models.load_model(model_path)


def run_live_prediction(config: AppConfig) -> None:
    model = load_model(config.model_path)
    cap = cv2.VideoCapture(config.camera_index)
    if not cap.isOpened():
        raise RuntimeError(f"Could not open camera index {config.camera_index}")

    mp_pose = get_pose_module()
    tts = SpeechEngine()
    last_message: str | None = None

    try:
        with mp_pose.Pose(
            min_detection_confidence=config.min_detection_confidence,
            min_tracking_confidence=config.min_tracking_confidence,
        ) as pose:
            while cap.isOpened():
                ok, frame = cap.read()
                if not ok:
                    break

                image, results = process_frame(frame, pose, mp_pose)
                vector = landmark_vector(results)

                if vector is not None:
                    output = model.predict(np.array([vector], dtype=np.float64), verbose=0)[0]
                    image, message = label_final_results(image, output)
                    if message != last_message:
                        tts.speak_async(message)
                        last_message = message

                cv2.imshow("Posture live feedback", image)
                if cv2.waitKey(20) & 0xFF == ord("q"):
                    break
    finally:
        cap.release()
        cv2.destroyAllWindows()
