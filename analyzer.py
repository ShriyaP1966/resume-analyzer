import PyPDF2

# Extract text from PDF
def extract_text(file):
    pdf_reader = PyPDF2.PdfReader(file)
    text = ""

    for page in pdf_reader.pages:
        text += page.extract_text()

    return text.lower()


# Simple skill database
job_roles = {
    "data scientist": ["python", "machine learning", "pandas", "numpy", "statistics"],
    "web developer": ["html", "css", "javascript", "react", "node"],
    "ai engineer": ["python", "deep learning", "tensorflow", "pytorch", "nlp"]
}


# Analyze resume
def analyze_resume(text, role):
    skills = job_roles.get(role.lower(), [])
    
    found = []
    missing = []

    for skill in skills:
        if skill in text:
            found.append(skill)
        else:
            missing.append(skill)

    match_score = int((len(found) / len(skills)) * 100) if skills else 0

    return found, missing, match_score