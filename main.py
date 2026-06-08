from flask import Flask, render_template, request, jsonify, send_file
from pathlib import Path
from app.detector import analyze_text
from app.report import save_report

app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 3 * 1024 * 1024


def read_uploaded_or_text(file_storage, text_value: str) -> str:
    if file_storage and file_storage.filename:
        return file_storage.read().decode("utf-8", errors="ignore")
    return text_value or ""


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/analyze", methods=["POST"])
def analyze():
    original = read_uploaded_or_text(request.files.get("original_file"), request.form.get("original_text", ""))
    submitted = read_uploaded_or_text(request.files.get("submitted_file"), request.form.get("submitted_text", ""))
    shingle_size = int(request.form.get("shingle_size", 5))

    if not original.strip() or not submitted.strip():
        return jsonify({"error": "Please provide both original and submitted text/documents."}), 400

    result = analyze_text(original, submitted, shingle_size=shingle_size)
    report_path = save_report(result)
    result["report_path"] = report_path
    return jsonify(result)


@app.route("/download-report")
def download_report():
    path = request.args.get("path")
    if not path or not Path(path).exists():
        return "Report not found", 404
    return send_file(path, as_attachment=True)


if __name__ == "__main__":
    app.run(debug=True)
