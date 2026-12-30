
import re

# List of skills
skills_list = [
    "Python",
    "Java",
    "C",
    "C++",
    "HTML",
    "CSS",
    "JavaScript",
    "React",
    "Flask",
    "SQL",
    "MySQL",
    "MongoDB",
    "Machine Learning",
    "Deep Learning",
    "Pandas",
    "NumPy",
    "Scikit-learn",
    "Data Structures",
    "OOP",
    "Excel",
    "Power BI",
    "Statistics",
    "GitHub",
    "VS Code",
    "Jupyter Notebook"
]


# Function to extract skills
def extract_skills(resume_text):

    found_skills = []

    for skill in skills_list:

        pattern = r"(?<!\w)" + re.escape(skill) + r"(?!\w)"

        if re.search(pattern, resume_text, re.IGNORECASE):
            found_skills.append(skill)

    return found_skills

