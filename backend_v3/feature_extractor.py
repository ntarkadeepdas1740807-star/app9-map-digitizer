import cv2
import numpy as np


def extract_features(classified, classes):

    results = []

    image_height = classified.shape[0]

    for idx, cls in enumerate(classes):

        class_value = idx + 1

        mask = (
            classified == class_value
        ).astype(np.uint8)

        if np.count_nonzero(mask) == 0:
            continue

        contours, _ = cv2.findContours(
            mask,
            cv2.RETR_EXTERNAL,
            cv2.CHAIN_APPROX_SIMPLE
        )

        clean_contours = []

        for contour in contours:

            area = cv2.contourArea(contour)

            if area < 5:
                continue

            clean_contours.append(contour)

        results.append({

            "class": {
                "name": cls["name"],
                "vectorType": cls["vectorType"]
            },

            "contours": clean_contours,

            "height": image_height

        })

    return results