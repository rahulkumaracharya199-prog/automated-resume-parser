import re

SKILLS = [
    "python", "java", "django", "flask",
    "html", "css", "javascript", "sql",
    "react", "machine learning"
]

HOBBIES = [
    "cricket", "coding", "reading", "music",
    "travel", "gaming", "acting", "writing"
]

def extract_details(text):
    lines = text.split("\n")
    name = lines[0].strip() if lines else "Not Found"

    email = re.findall(
        r"[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+",
        text
    )
    phone = re.findall(r"\+?\d[\d -]{8,12}\d", text)

    skills_found = [s for s in SKILLS if s.lower() in text.lower()]
    hobbies_found = [h for h in HOBBIES if h.lower() in text.lower()]

    # Education
    education = "Not Found"
    if "b.tech" in text.lower() or "bachelor" in text.lower():
        education = "Bachelor Degree"
    elif "m.tech" in text.lower() or "master" in text.lower():
        education = "Master Degree"

    # Experience (basic detection)
    experience = "Fresher"
    if "experience" in text.lower() or "intern" in text.lower():
        experience = "Has Internship / Experience"

    # Projects
    projects = "Not Mentioned"
    if "project" in text.lower():
        projects = "Projects Mentioned in Resume"

    return {
        "name": name,
        "email": email[0] if email else "Not Found",
        "phone": phone[0] if phone else "Not Found",
        "education": education,
        "skills": skills_found,
        "hobbies": hobbies_found,
        "experience": experience,
        "projects": projects
    }