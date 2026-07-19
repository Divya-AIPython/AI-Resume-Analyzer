import streamlit as st


def get_job_description():
    """
    Displays a text area for the user to paste
    the job description.
    """

    job_description = st.text_area(
        "📋 Paste Job Description",
        height=250,
        placeholder="Paste the job description here..."
    )

    return job_description