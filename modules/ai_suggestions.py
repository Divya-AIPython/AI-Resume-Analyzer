import os
from dotenv import load_dotenv
from google import genai

# Load environment variables explicitly
load_dotenv(override=True)
API_KEY = os.getenv("GEMINI_API_KEY")


def get_ai_suggestions_stream(resume_text, job_description, missing_skills):
    """
    Yields chunks of generated text from Gemini 3.6 Flash in real-time.
    """
    if not API_KEY or API_KEY == "your_actual_gemini_api_key_here":
        yield generate_fallback_response(missing_skills)
        return

    try:
        client = genai.Client(api_key=API_KEY.strip())
        skills_str = ", ".join(missing_skills) if missing_skills else "None"

        is_general_review = "General ATS Resume Review" in job_description

        if is_general_review:
            prompt = f"""
            You are an expert ATS resume reviewer and career coach.
            Perform a general ATS and quality review of체를 following resume text.

            Resume Content:
            {resume_text[:3000]}

            Please provide:
            1. 3 concrete bullet points on general resume strengths and formatting improvements.
            2. Advice on layout, action verbs, and professional summary enhancement.
            3. Clear, direct advice using Markdown formatting.
            """
        else:
            prompt = f"""
            You are an expert ATS resume reviewer and career coach.
            Analyze the following resume text against the provided job description.

            Resume Content:
            {resume_text[:2500]}

            Job Description:
            {job_description[:2500]}

            Identified Missing Skills:
            {skills_str}

            Please provide:
            1. 3 concrete bullet points on how to better align the resume with this job description.
            2. Actionable advice on incorporating missing skills.
            3. Clear, direct advice using Markdown formatting.
            """

        response = client.models.generate_content_stream(
            model="gemini-3.6-flash", 
            contents=prompt
        )

        for chunk in response:
            if chunk.text:
                yield chunk.text

    except Exception as e:
        print("\n[AI MODULE ERROR DETAILS]:", e, "\n")
        yield generate_fallback_response(missing_skills)


def generate_fallback_response(missing_skills):
    missing_str = ", ".join(missing_skills) if missing_skills else "None"
    return f"""
⚠️ **Unable to fetch live Gemini AI suggestions.**

**Quick Action Items to Improve Your Resume:**
* **Add Missing Skills:** Focus on incorporating these skills into your projects/experience: `{missing_str}`.
* **Format & Readability:** Ensure bullet points start with strong action verbs (e.g., *Developed*, *Managed*, *Optimized*).
* **Keyword Matching:** Mirror key phrases directly from the job description in your professional summary and experience sections.
"""