"""Legacy utilities used by old scripts.

New code should use modules under ``src/posture_ai``.
"""

from __future__ import annotations

from pathlib import Path
import sys

import cv2
import numpy as np

ROOT = Path(__file__).resolve().parent
SRC = ROOT / "src"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

from posture_ai.feedback import label_final_results  # noqa: E402
from posture_ai.mp_compat import get_pose_module  # noqa: E402
from posture_ai.vision import process_frame  # noqa: E402

mp_pose = get_pose_module()


def landmarks_list_to_array(landmark_list, image_shape):
    rows, cols, _ = image_shape
    if landmark_list is None:
        return None
    return np.asarray([(lmk.x * cols, lmk.y * rows) for lmk in landmark_list.landmark])


def label_params(frame, params, coords):
    if coords is None or params is None:
        return
    neck = (coords[11] + coords[12]) / 2
    cv2.putText(frame, f"Neck: {params[0]:.2f}", (int(neck[0]), int(neck[1]) + 5), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 2)


def get_frame(cap, pose, pose_module=None):
    ok, frame = cap.read()
    if not ok:
        return None, None
    pose_module = pose_module or mp_pose
    image, results = process_frame(frame, pose, pose_module)
    image = cv2.resize(image, (1920, 1080))
    return image, results


def get_points(results):
    landmark_list = results.pose_landmarks.landmark
    return {
        lm.name: np.array(
            [landmark_list[lm.value].x, landmark_list[lm.value].y, landmark_list[lm.value].z],
            dtype=np.float64,
        )
        for lm in mp_pose.PoseLandmark
    }


def get_image(image, pose, pose_module=None):
    pose_module = pose_module or mp_pose
    image, results = process_frame(image, pose, pose_module)
    return cv2.resize(image, (720, 480)), results
