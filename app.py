import os

from flask import Flask, request, jsonify, render_template
from werkzeug.utils import secure_filename

from nlp.text_extractor import extract_text
from nlp.resume_analyzer import analyze_resume


app = Flask(__name__)


# ------------------------------------------------
# Configuration
# ------------------------------------------------

UPLOAD_FOLDER = "uploads"

ALLOWED_EXTENSIONS = {
    "pdf",
    "doc",
    "docx"
}

app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

# Maximum file size = 5 MB
app.config["MAX_CONTENT_LENGTH"] = 5 * 1024 * 1024


# Create uploads folder if it doesn't exist
os.makedirs(UPLOAD_FOLDER, exist_ok=True)


# ------------------------------------------------
# Helper Function
# ------------------------------------------------

def allowed_file(filename):

    return (
        "." in filename
        and filename.rsplit(".", 1)[1].lower()
        in ALLOWED_EXTENSIONS
    )


# ------------------------------------------------
# Home Route
# ------------------------------------------------

@app.route("/")
def home():

    return render_template("index.html")


# ------------------------------------------------
# Analyze Resume Route
# ------------------------------------------------

@app.route("/analyze", methods=["POST"])
def analyze():

    try:

        # ------------------------------------------
        # Check Resume File
        # ------------------------------------------

        if "resume" not in request.files:

            return jsonify({
                "error": "No resume file uploaded."
            }), 400


        resume_file = request.files["resume"]


        # ------------------------------------------
        # Check Filename
        # ------------------------------------------

        if resume_file.filename == "":

            return jsonify({
                "error": "No file selected."
            }), 400


        # ------------------------------------------
        # Validate File Extension
        # ------------------------------------------

        if not allowed_file(resume_file.filename):

            return jsonify({
                "error": "Only PDF, DOC, and DOCX files are allowed."
            }), 400


        # ------------------------------------------
        # Get Job Description
        # ------------------------------------------

        job_description = request.form.get(
            "job_description",
            ""
        )
        print("Job Description:", job_description)

        if not job_description.strip():

            return jsonify({
                "error": "Job description is required."
            }), 400

        
        # ------------------------------------------
        # Save File
        # ------------------------------------------

        filename = secure_filename(
            resume_file.filename
        )

        file_path = os.path.join(
            app.config["UPLOAD_FOLDER"],
            filename
        )

        resume_file.save(file_path)


        # ------------------------------------------
        # Extract Resume Text
        # ------------------------------------------

        resume_text = extract_text(
            file_path
        )


        if not resume_text.strip():

            return jsonify({
                "error": "Could not extract text from resume."
            }), 400


        # ------------------------------------------
        # Analyze Resume
        # ------------------------------------------

        result = analyze_resume(
            resume_text,
            job_description
        )


        # ------------------------------------------
        # Delete Uploaded File
        # ------------------------------------------

        if os.path.exists(file_path):

            os.remove(file_path)


        # ------------------------------------------
        # Return JSON
        # ------------------------------------------

        return jsonify(result)


    except Exception as e:

        print("ERROR:", str(e))

        return jsonify({
            "error": "Something went wrong while analyzing the resume.",
            "details": str(e)
        }), 500


# --------------------------------------------------
# Error Handler
# --------------------------------------------------

@app.errorhandler(413)
def file_too_large(error):

    return jsonify({
        "error": "File size must be less than 5 MB."
    }), 413


# --------------------------------------------------
# Run Flask Application
# --------------------------------------------------

if __name__ == "__main__":

    app.run(
        debug=True,
        host="0.0.0.0",
        port=5000
    )