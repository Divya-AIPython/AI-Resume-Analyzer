import streamlit as st


def upload_resume():
    """
    Displays the resume upload widget.
    Returns the uploaded PDF file.
    """

    st.title("📄 AI Resume Analyzer")

    st.write(
        "Upload your resume and compare it against a job description."
    )

    uploaded_file = st.file_uploader(
        "Upload Resume (PDF)",
        type=["pdf"]
    )

    return uploaded_file