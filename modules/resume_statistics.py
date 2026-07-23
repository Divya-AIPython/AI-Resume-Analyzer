"""
Module: resume_statistics.py

Purpose:
Calculates useful resume statistics.
"""


def get_resume_statistics(
    resume_text,
    resume_skills
):
    """
    Calculates resume statistics.

    Parameters
    ----------
    resume_text : str
        Extracted resume text.

    resume_skills : list
        Skills extracted from the resume.

    Returns
    -------
    dict
        Resume statistics.
    """

    # -----------------------------
    # Word Count
    # -----------------------------

    words = resume_text.split()

    word_count = len(words)

    # -----------------------------
    # Character Count
    # -----------------------------

    character_count = len(resume_text)

    # -----------------------------
    # Line Count
    # -----------------------------

    lines = [
        line
        for line in resume_text.splitlines()
        if line.strip()
    ]

    line_count = len(lines)

    # -----------------------------
    # Estimated Pages
    # -----------------------------
    # Approximately 500 words/page

    estimated_pages = max(
        1,
        round(word_count / 500)
    )

    # -----------------------------
    # Skill Count
    # -----------------------------

    skill_count = len(set(resume_skills))

    # -----------------------------
    # Return Statistics
    # -----------------------------

    return {

        "Word Count": word_count,

        "Character Count": character_count,

        "Line Count": line_count,

        "Estimated Pages": estimated_pages,

        "Skill Count": skill_count
    }