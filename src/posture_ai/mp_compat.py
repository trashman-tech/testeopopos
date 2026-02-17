from __future__ import annotations

import mediapipe as mp


def get_pose_module():
    """Return MediaPipe pose module compatible with different package layouts."""
    try:
        return mp.solutions.pose
    except AttributeError:
        from mediapipe.python.solutions import pose  # type: ignore

        return pose


def get_drawing_utils():
    """Return MediaPipe drawing utils compatible with different package layouts."""
    try:
        return mp.solutions.drawing_utils
    except AttributeError:
        from mediapipe.python.solutions import drawing_utils  # type: ignore

        return drawing_utils
