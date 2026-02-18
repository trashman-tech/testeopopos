from __future__ import annotations

import math
from typing import Iterable

import numpy as np
from numpy.typing import NDArray

from posture_ai.mp_compat import get_pose_module

mp_pose = get_pose_module()

LANDMARKS_NECESARIOS: tuple[str, ...] = (
    "LEFT_SHOULDER",
    "RIGHT_SHOULDER",
    "LEFT_ANKLE",
    "RIGHT_ANKLE",
    "LEFT_WRIST",
    "RIGHT_WRIST",
    "LEFT_KNEE",
    "RIGHT_KNEE",
    "LEFT_HIP",
    "RIGHT_HIP",
)


def get_angle(v1: NDArray[np.float64], v2: NDArray[np.float64]) -> float:
    """Compute robust angle between vectors in radians."""
    mod_v1 = float(np.linalg.norm(v1))
    mod_v2 = float(np.linalg.norm(v2))
    if mod_v1 == 0.0 or mod_v2 == 0.0:
        return 0.0
    cos_theta = float(np.dot(v1, v2) / (mod_v1 * mod_v2))
    cos_theta = float(np.clip(cos_theta, -1.0, 1.0))
    return math.acos(cos_theta)


def get_length(vector: NDArray[np.float64]) -> float:
    return float(np.linalg.norm(vector))


def _build_points(results: object) -> dict[str, NDArray[np.float64]]:
    landmark_list = results.pose_landmarks.landmark
    points: dict[str, NDArray[np.float64]] = {}

    for landmark in mp_pose.PoseLandmark:
        ref = landmark_list[landmark.value]
        points[landmark.name] = np.array([ref.x, ref.y, ref.z], dtype=np.float64)

    points["MID_SHOULDER"] = (points["LEFT_SHOULDER"] + points["RIGHT_SHOULDER"]) / 2
    points["MID_HIP"] = (points["LEFT_HIP"] + points["RIGHT_HIP"]) / 2
    return points


def get_params(results: object, exercise: str = "squats", include_all: bool = False) -> NDArray[np.float64]:
    """Generate posture features from MediaPipe pose results."""
    if results.pose_landmarks is None:
        if exercise == "squats":
            return np.zeros((19, 3), dtype=np.float64) if include_all else np.zeros(5, dtype=np.float64)
        return np.zeros(2, dtype=np.float64)

    points = _build_points(results)

    theta_neck = get_angle(np.array([0.0, 0.0, -1.0]), points["NOSE"] - points["MID_HIP"])
    theta_k1 = get_angle(points["RIGHT_HIP"] - points["RIGHT_KNEE"], points["RIGHT_ANKLE"] - points["RIGHT_KNEE"])
    theta_k2 = get_angle(points["LEFT_HIP"] - points["LEFT_KNEE"], points["LEFT_ANKLE"] - points["LEFT_KNEE"])
    theta_k = (theta_k1 + theta_k2) / 2

    theta_h1 = get_angle(points["RIGHT_KNEE"] - points["RIGHT_HIP"], points["RIGHT_SHOULDER"] - points["RIGHT_HIP"])
    theta_h2 = get_angle(points["LEFT_KNEE"] - points["LEFT_HIP"], points["LEFT_SHOULDER"] - points["LEFT_HIP"])
    theta_h = (theta_h1 + theta_h2) / 2

    tibia_r = get_length(points["RIGHT_KNEE"] - points["RIGHT_HEEL"])
    tibia_l = get_length(points["LEFT_KNEE"] - points["LEFT_HEEL"])
    tibia_avg = (tibia_r + tibia_l) / 2 if (tibia_r + tibia_l) > 0 else 1.0
    norm_factor = (1 / tibia_avg) ** 0.5

    z1 = (points["RIGHT_ANKLE"][2] + points["RIGHT_HEEL"][2]) / 2 - points["RIGHT_FOOT_INDEX"][2]
    z2 = (points["LEFT_ANKLE"][2] + points["LEFT_HEEL"][2]) / 2 - points["LEFT_FOOT_INDEX"][2]
    z = ((z1 + z2) / 2) * norm_factor

    y_knee_l = float(np.mean([points["LEFT_ANKLE"][1], points["LEFT_HEEL"][1], points["LEFT_FOOT_INDEX"][1]]) - points["LEFT_KNEE"][1])
    y_knee_r = float(np.mean([points["RIGHT_ANKLE"][1], points["RIGHT_HEEL"][1], points["RIGHT_FOOT_INDEX"][1]]) - points["RIGHT_KNEE"][1])
    ky = ((y_knee_l + y_knee_r) / 2) * norm_factor

    if include_all:
        ordered: Iterable[NDArray[np.float64]] = (points[k] for k in list(points.keys())[:19])
        return np.round(np.array(list(ordered), dtype=np.float64) * norm_factor, 2)

    return np.round(np.array([theta_neck, theta_k, theta_h, z, ky], dtype=np.float64), 2)


def landmark_vector(results: object) -> NDArray[np.float64] | None:
    """Return flat vector for required landmarks only."""
    if results is None or results.pose_landmarks is None:
        return None

    landmark_list = results.pose_landmarks.landmark

    values: list[float] = []
    for name in LANDMARKS_NECESARIOS:
        idx = mp_pose.PoseLandmark[name].value
        point = landmark_list[idx]
        values.extend((point.x, point.y, point.z))

    return np.array(values, dtype=np.float64)
