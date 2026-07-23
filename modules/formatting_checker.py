"""
Module: formatting_checker.py

Purpose:
Checks whether the resume follows ATS-friendly
formatting guidelines.
"""

import re


def check_resume_formatting(resume_text):
    """
    Evaluates resume formatting quality.

    Parameters
    ----------
    resume_text : str

    Returns
    -------
    tuple
        (
            formatting_score,
            formatting_report
        )
    """

    score = 10

    report = {}

    words = resume_text.split()

    word_count = len(words)

    lines = resume_text.splitlines()

    # -----------------------------------------
    # Resume Length
    # -----------------------------------------

    if word_count < 250:

        report["Resume Length"] = (
            False,
            "Resume looks too short."
        )

        score -= 2

    elif word_count > 1200:

        report["Resume Length"] = (
            False,
            "Resume is too long."
        )

        score -= 2

    else:

        report["Resume Length"] = (
            True,
            "Good resume length."
        )

    # -----------------------------------------
    # Blank Lines
    # -----------------------------------------

    blank_lines = sum(
        1
        for line in lines
        if line.strip() == ""
    )

    if blank_lines > 25:

        report["Spacing"] = (
            False,
            "Too many blank lines."
        )

        score -= 1

    else:

        report["Spacing"] = (
            True,
            "Good spacing."
        )

    # -----------------------------------------
    # Capital Letters
    # -----------------------------------------

    uppercase_words = sum(
        1
        for word in words
        if len(word) > 3 and word.isupper()
    )

    if uppercase_words > 25:

        report["Capitalization"] = (
            False,
            "Too many capitalized words."
        )

        score -= 2

    else:

        report["Capitalization"] = (
            True,
            "Proper capitalization."
        )

    # -----------------------------------------
    # Bullet Points
    # -----------------------------------------

    bullet_pattern = r"[•●▪◦*-]"

    bullets = re.findall(
        bullet_pattern,
        resume_text
    )

    if len(bullets) < 3:

        report["Bullet Points"] = (
            False,
            "Use bullet points for readability."
        )

        score -= 2

    else:

        report["Bullet Points"] = (
            True,
            "Good use of bullet points."
        )

    # -----------------------------------------
    # Repeated Symbols
    # -----------------------------------------

    repeated_symbols = re.findall(
        r"([=*#_])\1{3,}",
        resume_text
    )

    if repeated_symbols:

        report["Symbols"] = (
            False,
            "Avoid decorative symbols."
        )

        score -= 1

    else:

        report["Symbols"] = (
            True,
            "No unnecessary symbols."
        )

    # -----------------------------------------
    # Long Paragraphs
    # -----------------------------------------

    paragraphs = resume_text.split("\n\n")

    long_paragraph = False

    for paragraph in paragraphs:

        if len(paragraph.split()) > 150:

            long_paragraph = True
            break

    if long_paragraph:

        report["Paragraph Size"] = (
            False,
            "Break large paragraphs into bullet points."
        )

        score -= 2

    else:

        report["Paragraph Size"] = (
            True,
            "Readable paragraph size."
        )

    score = max(score, 0)

    return score, report