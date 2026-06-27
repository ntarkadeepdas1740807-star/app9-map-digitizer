import zipfile
import os


def make_zip(
    shp_files,
    output_dir,
    project_name
):

    zip_path = os.path.join(
        output_dir,
        f"{project_name}.zip"
    )

    with zipfile.ZipFile(
        zip_path,
        "w",
        zipfile.ZIP_DEFLATED
    ) as z:

        for shp in shp_files:

            base = os.path.splitext(shp)[0]

            for ext in [

                ".shp",
                ".shx",
                ".dbf",
                ".prj",
                ".cpg"

            ]:

                file_path = base + ext

                if os.path.exists(file_path):

                    z.write(
                        file_path,
                        os.path.basename(
                            file_path
                        )
                    )

    return zip_path