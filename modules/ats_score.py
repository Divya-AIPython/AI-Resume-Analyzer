def calculate_ats_score(resume_skills, jd_skills):
    """
    Calculate ATS score based on matching skills.
    Returns:
        score,
        matching_skills,
        missing_skills
    """

    resume_set = set(skill.lower() for skill in resume_skills)
    jd_set = set(skill.lower() for skill in jd_skills)

    matching_skills = sorted(resume_set.intersection(jd_set))
    missing_skills = sorted(jd_set.difference(resume_set))

    if len(jd_set) == 0:
        score = 0
    else:
        score = round((len(matching_skills) / len(jd_set)) * 100)

    return score, matching_skills, missing_skills

