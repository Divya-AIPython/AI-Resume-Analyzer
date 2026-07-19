import streamlit as st

from modules.resume_upload import upload_resume
from modules.pdf_extractor import extract_text_from_pdf
from modules.resume_service import save_resume
from modules.skill_extractor import extract_skills
from modules.job_description import get_job_description
from modules.text_cleaner import clean_resume_text
from modules.email_extractor import extract_email
from modules.phone_extractor import extract_phone
from modules.ats_score import calculate_ats_score
from utils.file_utils import save_uploaded_file

st.set_page_config(
    page_title="AI Resume Analyzer",
    page_icon="📄",
    layout="wide"
)


uploaded_file = upload_resume()
job_description = get_job_description()

if uploaded_file:

    file_path = save_uploaded_file(uploaded_file)

    extracted_text = extract_text_from_pdf(file_path)

    cleaned_text = clean_resume_text(extracted_text)

    email = extract_email(cleaned_text)
    phone = extract_phone(cleaned_text)

    resume_skills = extract_skills(cleaned_text)
    jd_skills = extract_skills(job_description)

    score, matching_skills, missing_skills = calculate_ats_score(
        resume_skills,
        jd_skills
    )

    save_resume(
        uploaded_file.name,
        cleaned_text
    )

    st.success("✅ Resume analyzed successfully!")

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("📌 Candidate Information")
        st.write(f"📧 **Email:** {email}")
        st.write(f"📱 **Phone:** {phone}")

    with col2:
        st.subheader("📊 ATS Score")
        st.metric("Compatibility", f"{score}%")
        st.progress(score)

        if score >= 80:
            st.success("Excellent Resume Match")
        elif score >= 60:
            st.warning("Good Match - Some Improvements Needed")
        else:
            st.error("Low Match - Improve Your Resume")

    st.divider()

    col3, col4 = st.columns(2)

    with col3:
        st.subheader("🛠 Resume Skills")

        if resume_skills:
            for skill in resume_skills:
                st.write(f"✅ {skill}")
        else:
            st.warning("No skills detected.")

    with col4:
        st.subheader("📋 Job Description Skills")

        if jd_skills:
            for skill in jd_skills:
                st.write(f"✅ {skill}")
        else:
            st.warning("No skills detected.")

    st.divider()

    col5, col6 = st.columns(2)

    with col5:
        st.subheader("✅ Matching Skills")

        if matching_skills:
            for skill in matching_skills:
                st.success(skill.title())
        else:
            st.warning("No matching skills found.")

    with col6:
        st.subheader("❌ Missing Skills")

        if missing_skills:
            for skill in missing_skills:
                st.error(skill.title())
        else:
            st.success("No missing skills!")

    st.divider()

    with st.expander("📄 View Extracted Resume Text"):
        st.text_area(
            "Resume Content",
            cleaned_text,
            height=350
        )