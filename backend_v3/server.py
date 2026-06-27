from flask import Flask, request, send_file, jsonify
from flask_cors import CORS
import json
import tempfile

from classifier import classify_map
from feature_extractor import extract_features
from shp_exporter import export_shapefiles
from zip_outputs import make_zip

app = Flask(__name__)
CORS(app)


@app.route("/")
def home():
    return "App9 Backend Running"


@app.route("/process-map", methods=["POST"])
def process_map():

    try:

        image = request.files["image"]

        project_name = request.form["projectName"]

        classes = json.loads(
            request.form["classes"]
        )

        temp_dir = tempfile.mkdtemp()

        image_path = f"{temp_dir}/map.png"

        image.save(image_path)

        print("\n===================")
        print("PROJECT:", project_name)
        print("===================")

        classified = classify_map(
            image_path,
            classes
        )

        features = extract_features(
            classified,
            classes
        )

        shp_files = export_shapefiles(
            features,
            temp_dir,
            project_name
        )

        zip_path = make_zip(
            shp_files,
            temp_dir,
            project_name
        )

        return send_file(
            zip_path,
            as_attachment=True
        )

    except Exception as e:

        print(e)

        return jsonify({
            "status": "error",
            "message": str(e)
        }), 500


if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=5000,
        debug=True
    )