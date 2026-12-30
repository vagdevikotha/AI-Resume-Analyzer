
from PyPDF2 import PdfReader
from skill_extractor import extract_skills

# Read the PDF resume
pdf_path = "uploads/Vagdevi_Resume.pdf"

reader = PdfReader(pdf_path)

resume_text = ""

# Extract text from every page
for page in reader.pages:
    text = page.extract_text()

    if text:
        resume_text += text + "\n"

# Display extracted text
print("\n===== RESUME TEXT =====")
print(resume_text)

# Extract skills
skills = extract_skills(resume_text)

print("\n===== SKILLS IDENTIFIED =====")

for skill in skills:
    print("-", skill)

print("\nTotal skills found:", len(skills))
