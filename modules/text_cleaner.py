import re


def clean_resume_text(text):
    """
    Cleans extracted resume text by removing
    extra spaces and blank lines.
    """

    text = re.sub(r"\s+", " ", text)
    text = text.strip()

    return text