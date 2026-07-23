import re

def check_resume_health(resume_text):
    text = resume_text.lower()
    
    # 1. Email check
    has_email = bool(re.search(r"[\w\.-]+@[\w\.-]+\.\w+", text))
    
    # 2. Phone check (Updated to recognize 10+ digit raw phone numbers as well)
    has_phone = bool(
        re.search(r"\b\d{10}\b", resume_text) or  # Plain 10-digit numbers like 7358424899
        re.search(r"(\+?\d{1,3}[-.\s]?)?\(?\d{3}\)?[-.\s]?\d{3}[-.\s]?\d{4}", resume_text) or
        any(k in text for k in ["phone", "mobile", "tel", "contact"])
    )
    
    # 3. LinkedIn & GitHub
    has_linkedin = "linkedin" in text or "linkedin.com" in text
    has_github = "github" in text or "github.com" in text

    # Other health metrics...
    health_report = {
        "Email": has_email,
        "Phone": has_phone,
        "LinkedIn": has_linkedin,
        "GitHub": has_github,
        "Professional Summary": any(k in text for k in ["summary", "profile", "objective"]),
        "Education": any(k in text for k in ["education", "academic"]),
        "Skills": "skills" in text,
        "Projects": "project" in text,
        "Experience": any(k in text for k in ["experience", "employment", "internship"]),
        "Certifications": any(k in text for k in ["certification", "certifications", "licenses"])
    }

    return health_report