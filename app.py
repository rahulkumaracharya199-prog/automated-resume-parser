from flask import Flask, render_template, request
import os
import pdfplumber
from docx import Document
from parser.extract_entities import extract_details

app = Flask(__name__)

# Upload folder
UPLOAD_FOLDER = "resumes"
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

# Ensure upload folder exists
if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)


# ---------- TEXT EXTRACTION FUNCTIONS ----------

def extract_text_from_pdf(path):
    text = ""
    with pdfplumber.open(path) as pdf:
        for page in pdf.pages:
            page_text = page.extract_text()
            if page_text:
                text += page_text + "\n"
    return text


def extract_text_from_docx(path):
    doc = Document(path)
    text = ""
    for para in doc.paragraphs:
        text += para.text + "\n"
    return text


# ---------- ROUTES ----------

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        file = request.files.get("resume")

        if not file or file.filename == "":
            return "No file selected"

        filename = file.filename
        filepath = os.path.join(app.config["UPLOAD_FOLDER"], filename)
        file.save(filepath)

        # Decide file type
        if filename.lower().endswith(".pdf"):
            text = extract_text_from_pdf(filepath)
        elif filename.lower().endswith(".docx"):
            text = extract_text_from_docx(filepath)
        else:
            return "Only PDF or DOCX files are supported"

        # Extract resume details
        data = extract_details(text)

        return render_template("result.html", data=data)

    return render_template("index.html")


# ---------- MAIN ----------

if __name__ == "__main__":
    app.run(debug=True)