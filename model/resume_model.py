
import pandas as pd

from PyPDF2 import PdfReader
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


# Step 1: Read the actual PDF resume

pdf_path = "uploads/Vagdevi_Resume.pdf"

reader = PdfReader(pdf_path)

resume_text = ""

for page in reader.pages:
    text = page.extract_text()

    if text:
        resume_text += text + " "


# Step 2: Read the job roles dataset

data = pd.read_csv("dataset/job_roles.csv")


# Step 3: Combine required skills and job descriptions

job_descriptions = []

for index, row in data.iterrows():

    combined_text = (
        str(row["Required_Skills"]) + " " +
        str(row["Job_Description"])
    )

    job_descriptions.append(combined_text)


# Step 4: Add resume text to the descriptions

documents = [resume_text] + job_descriptions


# Step 5: Convert text into numerical features using TF-IDF

vectorizer = TfidfVectorizer(stop_words="english")

tfidf_matrix = vectorizer.fit_transform(documents)


# Step 6: Calculate cosine similarity

resume_vector = tfidf_matrix[0:1]

job_vectors = tfidf_matrix[1:]

similarity_scores = cosine_similarity(
    resume_vector,
    job_vectors
)


# Step 7: Display results

print("\n===== AI RESUME ANALYZER =====")

print("\nJOB ROLE SIMILARITY RESULTS")

for i, row in data.iterrows():

    job_role = row["Job_Role"]

    score = similarity_scores[0][i] * 100

    print("\nJob Role:", job_role)

    print("Similarity Score:", round(score, 2), "%")


# Step 8: Find the best matching job role

best_match_index = similarity_scores[0].argmax()

best_job_role = data.iloc[best_match_index]["Job_Role"]

print("\n================================")

print("BEST MATCHING JOB ROLE:", best_job_role)

print("================================")
