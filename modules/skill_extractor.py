SKILLS = {
    "python",
    "java",
    "c",
    "c++",
    "sql",
    "mysql",
    "postgresql",
    "mongodb",
    "git",
    "github",
    "html",
    "css",
    "javascript",
    "react",
    "streamlit",
    "flask",
    "django",
    "pandas",
    "numpy",
    "matplotlib",
    "scikit-learn",
    "tensorflow",
    "keras",
    "machine learning",
    "deep learning",
    "artificial intelligence",
    "nlp",
    "opencv",
    "docker",
    "linux",
    "aws",
    "azure"
}


def extract_skills(text):
    """
    Extracts matching technical skills from resume text.
    """

    text = text.lower()

    found_skills = []

    for skill in SKILLS:
        if skill in text:
            found_skills.append(skill.title())

    return sorted(found_skills)