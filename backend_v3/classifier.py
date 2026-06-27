import cv2
import numpy as np


def classify_map(image_path, classes):

    img = cv2.imread(image_path)

    img = cv2.cvtColor(
        img,
        cv2.COLOR_BGR2RGB
    )

    h, w, _ = img.shape

    classified = np.zeros(
        (h, w),
        dtype=np.uint8
    )

    class_means = []

    for cls in classes:

        samples = cls.get(
            "samples",
            []
        )

        if len(samples) == 0:

            class_means.append(None)

            continue

        class_means.append(
            np.mean(samples, axis=0)
        )

    for y in range(h):

        for x in range(w):

            pixel = img[y, x]

            best_class = 0

            best_distance = 999999

            for idx, mean_color in enumerate(class_means):

                if mean_color is None:
                    continue

                dist = np.linalg.norm(
                    pixel - mean_color
                )

                if dist < best_distance:

                    best_distance = dist
                    best_class = idx + 1

            classified[y, x] = best_class

    return classified