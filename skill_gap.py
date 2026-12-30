import pandas as pd

from PyPDF2 import PdfReader
from skill_extractor import extract_skills


# Read your actual PDF resume
pdf_path = "uploads/Vagdevi_Resume.pdf"

reader = PdfReader(pdf_path)

resume_text = ""

for page in reader.pages:
    text = page.extract_text()

    if text:
        resume_text += text + "\n"


# Extract skills from your PDF
resume_skills = extract_skills(resume_text)

print("\n===== RESUME SKILLS =====")
print(resume_skills)


# Read job roles dataset
data = pd.read_csv("dataset/job_roles.csv")


# Compare resume skills with job requirements
for index, row in data.iterrows():

    job_role = row["Job_Role"]

    required_skills = [
        skill.strip()
        for skill in row["Required_Skills"].split(",")
    ]

    matched_skills = []
    missing_skills = []

    for skill in required_skills:

        if skill.lower() in [
            s.lower() for s in resume_skills
        ]:
            matched_skills.append(skill)
        else:
            missing_skills.append(skill)

    match_percentage = (
        len(matched_skills) / len(required_skills)
    ) * 100

    print("\n================================")
    print("JOB ROLE:", job_role)
    print("Matched Skills:", matched_skills)
    print("Missing Skills:", missing_skills)
    print("Match Percentage:", round(match_percentage, 2), "%")