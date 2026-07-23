import streamlit as st

def upload_resume():
    return st.file_uploader(
        "Upload your resume",
        type=["pdf"],
        help="Maximum file size limit is 5 MB."
    )