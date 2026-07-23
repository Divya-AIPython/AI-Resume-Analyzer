"""
Module: resume_sections.py

Purpose:
Checks whether important ATS resume sections are present.
"""

import re


def check_resume_sections(resume_text):
    """
    Checks for important resume sections.

    Parameters
    ----------
    resume_text : str
        Extracted resume text.

    Returns
    -------
    tuple
        (
            section_score,
            found_sections,
            missing_sections
        )
    """

    text = resume_text.lower()

    section_keywords = {

        "Professional Summary": [
            "summary",
            "professional summary",
            "profile",
            "career objective",
            "objective"
        ],

        "Education": [
            "education",
            "academic",
            "qualification"
        ],

        "Skills": [
            "skills",
            "technical skills",
            "core skills",
            "competencies"
        ],

        "Projects": [
            "project",
            "projects"
        ],

        "Experience": [
            "experience",
            "work experience",
            "employment",
            "internship",
            "professional experience"
        ],

        "Certifications": [
            "certification",
            "certifications",
            "licenses"
        ]

    }

    found_sections = []
    missing_sections = []

    for section, keywords in section_keywords.items():

        found = False

        for keyword in keywords:

            pattern = r"\b" + re.escape(keyword) + r"\b"

            if re.search(pattern, text):

                found = True
                break

        if found:
            found_sections.append(section)

        else:
            missing_sections.append(section)

    total_sections = len(section_keywords)

    section_score = round(
        (len(found_sections) / total_sections) * 20
    )

    return (
        section_score,
        found_sections,
        missing_sections
    )