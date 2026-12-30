
from flask import Flask, render_template, request
import os
import re
import pandas as pd
from PyPDF2 import PdfReader
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

app = Flask(__name__)

# Step 35: Maximum Upload Size (5 MB)
app.config["MAX_CONTENT_LENGTH"] = 5 * 1024 * 1024

UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/analyze", methods=["POST"])
def analyze():

    if "resume" not in request.files:
        return "No resume uploaded"

    file = request.files["resume"]

    if file.filename == "":
        return "Please select a resume"

    # Step 37: Unsupported File Type Validation
    allowed_extensions = [".pdf"]

    file_extension = os.path.splitext(file.filename)[1].lower()

    if file_extension not in allowed_extensions:
        return "Unsupported file type! Please upload a PDF file only."

    # Step 34: Resume File Validation
    if len(file.read()) == 0:
        return "Uploaded file is empty. Please select a valid resume."

    file.seek(0)

    filepath = os.path.join(UPLOAD_FOLDER, "uploaded_resume.pdf")
    file.save(filepath)

    # Step 39: Upload Success Message
    print("Resume uploaded successfully!")

    # Step 36 and 38: PDF Error Handling
    try:
        reader = PdfReader(filepath)

        # Step 38: Check Password-Protected PDF
        if reader.is_encrypted:
            return "Password-protected PDF! Please upload an unlocked PDF."

        resume_text = ""

        for page in reader.pages:
            text = page.extract_text()
            if text:
                resume_text += text + " "

    except Exception:
        return "Invalid or damaged PDF file. Please upload a valid PDF."

    if not resume_text.strip():
        return "Unable to extract text from this PDF"

    # Load dataset
    df = pd.read_csv("dataset/job_roles.csv")

    job_text = (
        df["Required_Skills"].fillna("") + " " +
        df["Job_Description"].fillna("")
    )

    # TF-IDF vectorization
    documents = [resume_text] + job_text.tolist()

    vectorizer = TfidfVectorizer(stop_words="english")
    vectors = vectorizer.fit_transform(documents)

    # Calculate cosine similarity
    similarity = cosine_similarity(
        vectors[0:1], vectors[1:]
    )[0]

    # Step 27: Find top 3 job roles
    top_indices = similarity.argsort()[::-1][:3]

    top_roles = []

    for index in top_indices:
        top_roles.append({
            "role": df.iloc[index]["Job_Role"],
            "score": round(similarity[index] * 100, 2)
        })

    # Best matching job role
    best_index = top_indices[0]
    best_role = df.iloc[best_index]["Job_Role"]
    score = round(similarity[best_index] * 100, 2)

    # Extract required skills
    required_skills = [
        skill.strip()
        for skill in str(
            df.iloc[best_index]["Required_Skills"]
        ).split(",")
        if skill.strip()
    ]

    # Step 31: Improved Resume Skill Extraction
    matched_skills = []
    missing_skills = []

    resume_text_lower = resume_text.lower()

    for skill in required_skills:

        pattern = r'(?<!\w)' + re.escape(skill.lower()) + r'(?!\w)'

        if re.search(pattern, resume_text_lower):
            matched_skills.append(skill)
        else:
            missing_skills.append(skill)

    # Step 29: Skill Learning Recommendations
    learning_resources = {
        "python": "Learn Python basics, functions and OOP.",
        "java": "Learn Java programming and object-oriented concepts.",
        "html": "Learn HTML tags and webpage structure.",
        "css": "Learn CSS styling, layouts and responsive design.",
        "javascript": "Learn JavaScript fundamentals and DOM manipulation.",
        "react": "Learn React components, props and hooks.",
        "sql": "Learn SQL queries, joins and database management.",
        "machine learning": "Learn supervised learning and model building.",
        "pandas": "Learn data cleaning and analysis using Pandas.",
        "numpy": "Learn arrays and numerical operations using NumPy.",
        "flask": "Learn Flask routing and web application development.",
        "mongodb": "Learn MongoDB CRUD operations and database concepts."
    }

    recommendations = []

    for skill in missing_skills:
        suggestion = learning_resources.get(
            skill.lower(),
            "Learn the fundamentals of " + skill + " and practice with projects."
        )

        recommendations.append({
            "skill": skill,
            "suggestion": suggestion
        })

    # Calculate skill match percentage
    if required_skills:
        skill_percentage = round(
            len(matched_skills) / len(required_skills) * 100, 2
        )
    else:
        skill_percentage = 0

    # Display results
    return render_template(
        "result.html",
        best_role=best_role,
        score=score,
        matched_skills=matched_skills,
        missing_skills=missing_skills,
        skill_percentage=skill_percentage,
        top_roles=top_roles,
        recommendations=recommendations
    )


# Step 35: Handle Large File Upload Error
@app.errorhandler(413)
def file_too_large(error):
    return "File is too large! Please upload a PDF smaller than 5 MB.", 413


if __name__ == "__main__":
    app.run(debug=True)
