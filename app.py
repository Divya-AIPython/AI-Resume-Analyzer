import os
import streamlit as st

# Standard Modules
from modules.ats_guidelines import show_ats_guidelines
from modules.resume_upload import upload_resume
from modules.resume_extractor import extract_text_from_pdf
from modules.resume_service import save_resume
from modules.skill_extractor import extract_skills
from modules.text_cleaner import clean_resume_text
from modules.email_extractor import extract_email
from modules.phone_extractor import extract_phone
from modules.ats_score import calculate_ats_score
from modules.ai_suggestions import get_ai_suggestions_stream
from modules.formatting_checker import check_resume_formatting
from modules.resume_health import check_resume_health
from modules.resume_sections import check_resume_sections
from modules.dashboard import ats_gauge, skill_pie_chart
from modules.job_description import get_job_description
from utils.file_utils import save_uploaded_file
from modules.auth import register_user, authenticate_user
from dotenv import load_dotenv

load_dotenv()

with open("styles.css") as f:
    st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)
# -----------------------------------------------------
# Page Setup
# -----------------------------------------------------
st.set_page_config(
    page_title="AI Resume Analyzer",
    page_icon="📄",
    layout="wide"
)
# Initialize session states
if "logged_in" not in st.session_state:
    st.session_state["logged_in"] = False
if "user_id" not in st.session_state:
    st.session_state["user_id"] = None
if "username" not in st.session_state:
    st.session_state["username"] = None
if "signup_error" not in st.session_state:
    st.session_state["signup_error"] = ""
if "signup_success_msg" not in st.session_state:
    st.session_state["signup_success_msg"] = ""

# Check if we need to clear form inputs on reload
if "clear_signup_form" in st.session_state and st.session_state["clear_signup_form"]:
    st.session_state["signup_user_box"] = ""
    st.session_state["signup_pass_box"] = ""
    st.session_state["clear_signup_form"] = False

# Modern Custom Styling to fix alignment and top padding
st.markdown("""
    <style>
    .block-container {
        padding-top: 3rem !important;
    }
    </style>
""", unsafe_allow_html=True)
if not st.session_state["logged_in"]:
    col1, col2, col3 = st.columns([1, 1.2, 1])
    
    with col2:
        st.markdown("<h2 style='text-align: center;'>📄 AI Resume Analyzer</h2>", unsafe_allow_html=True)
        st.markdown("<p style='text-align: center; color: gray;'>Please log in or create an account to continue.</p>", unsafe_allow_html=True)
        
        tab1, tab2 = st.tabs(["🔑 Log In", "📝 Sign Up"])
        
        with tab1:
            st.markdown("<br>", unsafe_allow_html=True)
            login_username = st.text_input("Username", key="login_user_box")
            login_password = st.text_input("Password", type="password", key="login_pass_box")
            
            st.markdown("<br>", unsafe_allow_html=True)
            if st.button("Log In", use_container_width=True):
                if login_username and login_password:
                    success, message, user_id = authenticate_user(login_username, login_password)
                    if success:
                        st.session_state["logged_in"] = True
                        st.session_state["user_id"] = user_id
                        st.session_state["username"] = login_username
                        st.rerun()
                    else:
                        st.error(message)
                else:
                    st.warning("Please fill in all fields.")
                    
        with tab2:
            st.markdown("<br>", unsafe_allow_html=True)
            
            def clear_error():
                st.session_state["signup_error"] = ""

            signup_username = st.text_input("Choose a Username", key="signup_user_box", on_change=clear_error)
            
            if st.session_state["signup_error"] and "already exists" in st.session_state["signup_error"]:
                st.error(st.session_state["signup_error"])
            
            signup_password = st.text_input("Choose a Password", type="password", key="signup_pass_box", on_change=clear_error)
            
            st.caption(
                "🔒 **Password Requirements:** Min 8 chars, 1 uppercase, 1 lowercase, 1 number, and 1 special character."
            )
            
            if st.session_state["signup_error"] and "already exists" not in st.session_state["signup_error"]:
                st.error(st.session_state["signup_error"])
                
            if st.session_state["signup_success_msg"]:
                st.success(st.session_state["signup_success_msg"])

            st.markdown("<br>", unsafe_allow_html=True)
            if st.button("Create Account", use_container_width=True):
                if signup_username and signup_password:
                    success, message = register_user(signup_username, signup_password)
                    if success:
                        st.session_state["clear_signup_form"] = True
                        st.session_state["signup_error"] = ""
                        st.session_state["signup_success_msg"] = message
                        st.rerun()
                    else:
                        st.session_state["signup_success_msg"] = ""
                        st.session_state["signup_error"] = message
                        st.rerun()
                else:
                    st.warning("Please fill in all fields.")
                    
    st.stop()

# -----------------------------------------------------
# MAIN APP (Loads only after successful login)
# -----------------------------------------------------
st.sidebar.success(f"Logged in as: **{st.session_state['username']}**")
if st.sidebar.button("Log Out"):
    st.session_state["logged_in"] = False
    st.session_state["user_id"] = None
    st.session_state["username"] = None
    st.rerun()

st.markdown("<br>", unsafe_allow_html=True)
st.markdown(f"👋 Welcome back, **{st.session_state['username']}**! Welcome to your personalized resume analysis workspace!")

# --- Put the rest of your existing app.py code below this point ---


if os.path.exists("styles.css"):
    with open("styles.css") as f:
        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

# -----------------------------------------------------
# Header
# -----------------------------------------------------
st.markdown("""
<div style="
background: linear-gradient(135deg, #0EA5E9, #06B6D4, #14B8A6);
padding:28px;
border-radius:16px;
text-align:center;
color:white;
box-shadow:0px 6px 20px rgba(0,0,0,0.15);
margin-bottom:25px;
">
<h1 style="margin:0;">📄 AI Resume Analyzer</h1>
<h4 style="margin-top:5px; opacity:0.9;">Analyze • Improve • Get Interview Ready</h4>
</div>
""", unsafe_allow_html=True)

st.write("")

# -----------------------------------------------------
# Inputs Section
# -----------------------------------------------------
st.subheader("📄 Upload Resume")
st.caption("📌 Supported format: **PDF** | File size: **Maximum 5 MB**")
uploaded_file = upload_resume()

if uploaded_file is not None and uploaded_file.size > 5 * 1024 * 1024:
    st.error("❌ File size exceeds 5 MB. Please upload a smaller file.")
    st.stop()

st.subheader("📋 Paste Job Description")
job_description = get_job_description()

# Define 'analyze' by capturing the button click
analyze = st.button("Analyze Resume 🚀", type="primary",use_container_width=True)

if uploaded_file and analyze:
    with st.spinner("Analyzing resume against job description... Please wait ⏳"):
        pass

# -----------------------------------------------------
# Main Execution Logic (Job Description is Optional)
# -----------------------------------------------------
if uploaded_file and analyze:
    # 1. File Handling & Extraction
    file_path = save_uploaded_file(uploaded_file)
    extracted_text = extract_text_from_pdf(file_path)
    cleaned_text = clean_resume_text(extracted_text)

    # 2. Extract Key Details
    email = extract_email(cleaned_text)
    phone = extract_phone(cleaned_text)
    resume_skills = extract_skills(cleaned_text)

    # Check if job description was provided or left blank
    if job_description and job_description.strip():
        jd_skills = extract_skills(job_description)
    else:
        jd_skills = []
        job_description = "General ATS Resume Review (No specific job description provided)."

    # 3. Diagnostic Checks
    section_score, found_sections, missing_sections = check_resume_sections(cleaned_text)
    health_report = check_resume_health(cleaned_text)
    formatting_score, formatting_report = check_resume_formatting(cleaned_text)

    # 4. ATS Score Calculation
    (
        overall_score,
        breakdown,
        completeness_breakdown,
        matching_skills,
        missing_skills
    ) = calculate_ats_score(
        resume_skills,
        jd_skills,
        section_score,
        health_report,
        formatting_score
    )

    # 5. Database Logging
    save_resume(uploaded_file.name, cleaned_text)

    st.success("✅ Analysis Complete!")

    # -----------------------------------------------------
    # SECTION 1: Candidate Contact Info & Overall ATS Match
    # -----------------------------------------------------
    col1, col2 = st.columns(2)

    with col1:
        st.subheader("👤 Candidate Contact Information")
        with st.container(border=True, height=140):
            st.write(f"**📧 Email:** {email}")
            st.write(f"**📱 Phone:** {phone}")

    with col2:
        st.subheader("📊 Overall ATS Match")
        with st.container(border=True, height=140):
            st.markdown(f"<h1 style='text-align:center; color:#0EA5E9; margin:0; line-height:1;'>{overall_score}%</h1>", unsafe_allow_html=True)
            st.write("")
            st.progress(overall_score / 100)

    st.divider()
   # Determine if this is a general review or targeted job description match
    is_general_review = "General ATS Resume Review" in job_description

    # -----------------------------------------------------
    # SECTION 2: Visual Analytics Dashboard
    # -----------------------------------------------------
    st.subheader("📈 Visual Analytics Dashboard")
    d_col1, d_col2 = st.columns(2)

    with d_col1:
        with st.container(border=True, height=340):
            st.plotly_chart(ats_gauge(overall_score), width="stretch")

    # Only show skill pie chart if a target job description was provided
    if not is_general_review:
        with d_col2:
            with st.container(border=True, height=340):
                st.plotly_chart(skill_pie_chart(matching_skills, missing_skills), width="stretch")
    else:
        with d_col2:
            with st.container(border=True, height=340):
                st.markdown("### 📊 Skill Analysis")
                st.info("ℹ️ Paste a job description above to unlock specific skill matching and gap analysis charts.")

    # -----------------------------------------------------
    # SECTION 3: Skill Breakdown (Matching vs Missing)
    # -----------------------------------------------------
    if not is_general_review:
        st.subheader("🛠 Skill Breakdown")
        s_col1, s_col2 = st.columns(2)

        with s_col1:
            with st.container(border=True, height=160):
                st.markdown("### ✅ Matching Skills")
                st.write(", ".join([s.title() for s in matching_skills]) if matching_skills else "None found")

        with s_col2:
            with st.container(border=True, height=160):
                st.markdown("### ❌ Missing Skills")
                st.write(", ".join([s.title() for s in missing_skills]) if missing_skills else "None! Great match.")

        st.divider()
    # -----------------------------------------------------
    # SECTION 4: Diagnostics & Formatting Quality
    # -----------------------------------------------------
    st.subheader("🩺 Diagnostics & Formatting Quality")
    b_col1, b_col2 = st.columns(2)

    with b_col1:
        with st.container(border=True, height=400):
            st.markdown("### 🏥 Resume Section Checks")
            for item, exists in health_report.items():
                status = "✅ Present" if exists else "❌ Missing"
                st.write(f"**{item}:** {status}")

    with b_col2:
        with st.container(border=True, height=400):
            st.markdown(f"### 🖌 Formatting Score: {formatting_score}/10")
            for check_name, (passed, msg) in formatting_report.items():
                icon = "✅" if passed else "⚠️"
                st.write(f"{icon} **{check_name}:** {msg}")

    st.divider()

    # -----------------------------------------------------
    # SECTION 5: Gemini AI Recommendations (Streaming)
    # -----------------------------------------------------
    st.subheader("🤖 Gemini AI Recommendations")

    with st.container(border=True):
        st.write_stream(
            get_ai_suggestions_stream(
                cleaned_text, 
                job_description, 
                missing_skills
            )
        )

    st.divider()

    # -----------------------------------------------------
    # SECTION 6: ATS Guidelines
    # -----------------------------------------------------
    st.subheader("📘 ATS Guidelines & Best Practices")
    guidelines = show_ats_guidelines()
    with st.expander("Expand ATS Tips & Rules"):
        st.markdown("#### ✅ Do's")
        for item in guidelines.get("dos", []):
            st.write(f"- {item}")
        st.markdown("#### ❌ Don'ts")
        for item in guidelines.get("donts", []):
            st.write(f"- {item}")
        if "tips" in guidelines:
            st.markdown("#### 💡 Extra Tips")
            for item in guidelines["tips"]:
                st.write(f"- {item}")

elif not uploaded_file and analyze:
    st.info("📄 Please upload your Resume to continue.")
else:
    st.info("👋 Upload a resume above and click **Analyze Resume** to begin (Job description is optional)!")