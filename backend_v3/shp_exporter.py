import os
import geopandas as gpd

from shapely.geometry import (
    Point,
    LineString,
    Polygon
)


def export_shapefiles(
    features,
    output_dir,
    project_name
):

    outputs = []

    for item in features:

        cls = item["class"]

        class_name = cls["name"]

        vector_type = cls["vectorType"]

        image_height = item["height"]

        if vector_type == "ignore":
            continue

        geometries = []

        for contour in item["contours"]:

            try:

                pts = contour.squeeze().copy()

                if len(pts.shape) < 2:
                    continue

                # Flip Y axis
                pts[:, 1] = (
                    image_height -
                    pts[:, 1]
                )

                if vector_type == "point":

                    if len(pts) < 3:
                        continue

                    poly = Polygon(pts)

                    if not poly.is_valid:
                        poly = poly.buffer(0)

                    if poly.is_empty:
                        continue

                    geometries.append(
                        poly.centroid
                    )

                elif vector_type == "line":

                    if len(pts) < 2:
                        continue

                    geometries.append(
                        LineString(pts)
                    )

                elif vector_type == "polygon":

                    if len(pts) < 3:
                        continue

                    poly = Polygon(pts)

                    if not poly.is_valid:
                        poly = poly.buffer(0)

                    if poly.is_empty:
                        continue

                    geometries.append(
                        poly
                    )

            except Exception as e:

                print(
                    f"{class_name}: {e}"
                )

        if len(geometries) == 0:

            print(
                f"No geometries for {class_name}"
            )

            continue

        gdf = gpd.GeoDataFrame(
            {
                "class":
                [class_name] *
                len(geometries)
            },
            geometry=geometries,
            crs="EPSG:4326"
        )

        shp_path = os.path.join(
            output_dir,
            f"{project_name}_{class_name}.shp"
        )

        gdf.to_file(
            shp_path
        )

        outputs.append(
            shp_path
        )

        print(
            f"Saved: {shp_path}"
        )

    return outputs