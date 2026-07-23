"""
Module: ats_score.py

Purpose:
Calculates an intelligent ATS score using
multiple resume quality factors.
"""


def calculate_ats_score(
    resume_skills,
    jd_skills,
    section_score,
    health_report,
    formatting_score
):
    """
    Returns

    overall_score
    score_breakdown
    matching_skills
    missing_skills
    """

    # ==========================================
    # Skill Matching (40)
    # ==========================================

    resume_set = {
        skill.lower()
        for skill in resume_skills
    }

    jd_set = {
        skill.lower()
        for skill in jd_skills
    }

    matching_skills = sorted(
        list(
            resume_set.intersection(jd_set)
        )
    )

    missing_skills = sorted(
        list(
            jd_set - resume_set
        )
    )

    if len(jd_set) == 0:

        skills_score = 40

    else:

        skills_score = round(
            (len(matching_skills) / len(jd_set)) * 40
        )

    # ==========================================
    # Resume Sections (20)
    # ==========================================

    sections_score = section_score

    # ==========================================
    # Resume Health (15)
    # ==========================================

    total_items = len(health_report)

    available_items = sum(
        health_report.values()
    )

    health_score = round(
        (available_items / total_items) * 15
    )

    # ==========================================
    # Formatting (15)
    # ==========================================

    formatting = round(
        (formatting_score / 10) * 15
    )

    # ==========================================
    # Bonus Quality (10)
    # ==========================================
        # ==========================================
    # Resume Completeness (10 Marks)
    # ==========================================

    completeness_score = 0

    completeness_breakdown = {}

    checks = {

        "Professional Summary": 2,
        "LinkedIn": 2,
        "GitHub": 2,
        "Certifications": 2,
        "Projects": 2

    }

    for item, marks in checks.items():

        if health_report.get(item, False):

            completeness_score += marks
            completeness_breakdown[item] = marks

        else:

            completeness_breakdown[item] = 0

    # ==========================================
    # Final ATS Score
    # ==========================================

    overall_score = (

        skills_score +

        sections_score +

        health_score +

        formatting +

        completeness_score

    )

    overall_score = min(overall_score, 100)

    # ==========================================
    # Score Breakdown
    # ==========================================

    breakdown = {

        "Skills Match": skills_score,

        "Resume Sections": sections_score,

        "Resume Health": health_score,

        "ATS Formatting": formatting,

        "Resume Completeness": completeness_score

    }

    return (

        overall_score,

        breakdown,

        completeness_breakdown,

        matching_skills,

        missing_skills

    )
    
