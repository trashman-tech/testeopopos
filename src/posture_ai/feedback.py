from __future__ import annotations

import cv2
import numpy as np
from numpy.typing import NDArray

from posture_ai.config import DEFAULT_LABELS


def label_final_results(
    image,
    output: NDArray[np.float64],
    threshold: float = 0.5,
) -> tuple[object, str]:
    idx = int(np.argmax(output))
    score = float(output[idx])

    if score > threshold and idx < len(DEFAULT_LABELS):
        message = DEFAULT_LABELS[idx]
        color = (13, 13, 205)
    else:
        message = "Todo bien"
        color = (42, 210, 48)

    image_height, _, _ = image.shape
    cv2.rectangle(image, (0, 0), (image_height, 74), color, -1)
    cv2.putText(image, message, (10, 43), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 2)
    return image, message
