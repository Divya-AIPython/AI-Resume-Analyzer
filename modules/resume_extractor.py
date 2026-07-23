import os
import pdfplumber
from docx import Document


def extract_text_from_pdf(file_path):
    """
    Extracts text from PDF and DOCX files.

    Args:
        file_path (str): Path to the resume file.

    Returns:
        str: Extracted text.
    """

    extension = os.path.splitext(file_path)[1].lower()

    # ==========================
    # PDF
    # ==========================

    if extension == ".pdf":

        extracted_text = ""

        with pdfplumber.open(file_path) as pdf:

            for page in pdf.pages:

                page_text = page.extract_text()

                if page_text:
                    extracted_text += page_text + "\n"

        return extracted_text

    # ==========================
    # DOCX
    # ==========================

    elif extension == ".docx":

        document = Document(file_path)

        extracted_text = "\n".join(
            paragraph.text
            for paragraph in document.paragraphs
            if paragraph.text.strip()
        )

        return extracted_text

    # ==========================
    # Unsupported Format
    # ==========================

    else:

        raise ValueError(
            "Unsupported file format. Please upload a PDF or DOCX file."
        )