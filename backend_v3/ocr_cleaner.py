from pathlib import Path

import cv2
import easyocr


reader = easyocr.Reader(
    ['en'],
    gpu=False
)


def remove_text(
    input_image,
    output_image
):

    image = cv2.imread(
        str(input_image)
    )

    results = reader.readtext(
        str(input_image)
    )

    for result in results:

        bbox = result[0]

        x1 = int(bbox[0][0])
        y1 = int(bbox[0][1])

        x2 = int(bbox[2][0])
        y2 = int(bbox[2][1])

        cv2.rectangle(

            image,

            (x1, y1),

            (x2, y2),

            (255, 255, 255),

            -1

        )

    cv2.imwrite(
        str(output_image),
        image
    )

    return output_image