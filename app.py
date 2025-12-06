from flask import Flask, request, jsonify
import os

app = Flask(__name__)

# Folder to store uploaded videos
UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

@app.route("/upload", methods=["POST"])
def upload_video():
    # Check if file part exists
    if "file" not in request.files:
        return jsonify({"error": "No file part"}), 400

    file = request.files["file"]

    # Check if filename is empty
    if file.filename == "":
        return jsonify({"error": "No file selected"}), 400

    # Allow only .mp4 files
    if file.filename.lower().endswith(".mp4"):
        filepath = os.path.join(app.config["UPLOAD_FOLDER"], file.filename)
        file.save(filepath)
        return jsonify({"message": "Upload successful", "path": filepath}), 200

    return jsonify({"error": "Only .mp4 files allowed"}), 400


@app.route("/", methods=["GET"])
def index():
    return """
    <h2>Upload MP4 Video</h2>
    <form action="/upload" method="POST" enctype="multipart/form-data">
        <input type="file" name="file" accept="video/mp4" required>
        <button type="submit">Upload</button>
    </form>
    """

if __name__ == "__main__":
    app.run(debug=True)
