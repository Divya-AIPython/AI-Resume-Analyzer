# 🚀 AI-Resume-Analyzer

![Python](https://img.shields.io/badge/Python-3.10+-blue?logo=python)
![Streamlit](https://img.shields.io/badge/Streamlit-Latest-FF4B4B?logo=streamlit)
![MySQL](https://img.shields.io/badge/MySQL-Aiven%20Cloud-4479A1?logo=mysql)
![Plotly](https://img.shields.io/badge/Plotly-Interactive%20Charts-3F4F75?logo=plotly)
![License](https://img.shields.io/badge/License-MIT-green)

An intelligent, full-stack web application built with **Streamlit** and **Python** designed to help job seekers optimize their resumes, match job descriptions, and evaluate ATS compatibility with deep data insights.


## 📖 Overview
In today’s competitive job market, companies utilize Applicant Tracking Systems (ATS) to filter resumes before a human ever sees them. Many qualified candidates get rejected simply due to poor formatting or missing keywords. **AI-Resume-Analyzer** bridges this gap by acting as an intelligent career companion, providing deep diagnostic insights, ATS scoring, and targeted skill enhancements to help users stand out to recruiters.


## 🎯 Problem Statement
Job seekers frequently struggle with:
* **ATS Rejection:** Resumes getting automatically filtered out due to a lack of keyword optimization or improper document structure.
* **Lack of Actionable Feedback:** General rejection emails or confusion over why a resume is not performing well.
* **Manual Customization Fatigue:** Difficulty tailoring resumes efficiently for different job descriptions.


## 🎯 Objectives
* To build an automated evaluation tool that calculates a clear ATS compatibility score.
* To parse unstructured PDF resumes accurately and extract essential sections (skills, experience, education).
* To provide precise skill-matching insights against custom job descriptions.
* To deliver actionable suggestions and structural recommendations to improve recruiter visibility.


## ✨ Key Features
* **Secure Authentication:** User sign-up and login system backed by a MySQL database with strict password validation.
* **AI-Powered Resume Parsing:** Extracts contact information, skills, experience, and education from uploaded PDF resumes.
* **ATS Score Evaluation:** Analyzes resume structure and content to provide a comprehensive Applicant Tracking System (ATS) score.
* **Skill Matching:** Compares resume skills directly against target job descriptions to identify missing keywords.
* **Actionable Suggestions:** Provides intelligent feedback and structural tips to improve resume visibility.
* **Interactive Visualizations:** Uses Plotly to render clear performance metrics and resume section statistics.


## 🔄 System Workflow
1. **User Authentication:** The user logs in or registers securely using the MySQL-backed authentication system.
2. **Resume Upload:** The user uploads their resume in PDF format.
3. **Data Extraction:** PyPDF2/pdfplumber parses the document text, breaking it down into structured sections (skills, experience, etc.).
4. **Analysis & ATS Scoring:** The app evaluates formatting, keyword density, and overall structure to compute an ATS score.
5. **Job Description Matching (Optional):** The user inputs a target job description to run a side-by-side keyword compatibility analysis.
6. **Reporting & Feedback:** Interactive dashboards and charts render actionable insights and improvement suggestions.


## 🛠️ Technologies Used
* **Frontend & UI:** Streamlit, Custom CSS (`styles.css`)
* **Backend & Logic:** Python
* **Database:** MySQL (Cloud-hosted via Aiven (Free Tier))
* **Data Processing & Parsing:** Pandas, PyPDF2, pdfplumber
* **Visualization:** Plotly
* **API:** Google Gemini API

## 📁 Project Structure

```text
AI-Resume-Analyzer/
│
├── .streamlit/
├── database/
├── modules/
├── utils/
├── app.py
├── styles.css
├── requirements.txt
└── .gitignore
```
## Prerequisites

- Python 3.10+
- MySQL Server
- Git

## ⚙️How to Run

Follow these steps to run the project locally on your machine:

1. Clone the Repository
```Bash
git clone https://github.com/Divya-AIPython/AI-Resume-Analyzer.git
cd AI-Resume-Analyzer
```

2. Create and Activate a Virtual Environment

```Bash
python -m venv venv
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate
├── styles.css            # Custom global design and theme styling
├── requirements.txt      # Project dependencies
└── .gitignore            # Git ignore rules for sensitive files and environments
```

3. Install Dependencies

```Bash
pip install -r requirements.txt
```

4. Configure Environment Variables

Create a `.env` file and configure your Aiven MySQL Cloud Database credentials:

```env
DB_HOST=your_database_host
DB_USER=your_database_user
DB_PASSWORD=your_database_password
DB_NAME=your_database_name
DB_PORT=your_database_port
GEMINI_API_KEY=your_api_key
```
5. Run the Application

```Bash
streamlit run app.py
```
## Screenshots

![login](screenshots/analyzer_login_page.png)
![dashboard](screenshots/App_1.png)
![Analysis](screenshots/App_2.png)
![ATS score](screenshots/App_3.png)
![Resume Health](screenshots/App_4.png)
![AI Suggestions](screenshots/App_5.png)
![Tips](screenshots/App_6.png)


## 🔮 Future Enhancements

* Support for multiple resume templates.
* AI-powered resume rewriting.
* Resume version history.
* Cover letter generation.
* Exporting customized optimization reports as PDF files.
* Multi-language resume parsing support.

## Conclusion
The AI-Resume-Analyzer successfully bridges the gap between job applicants and automated hiring filters. By leveraging modern web frameworks and deep data processing, it empowers users to present their professional history in the most optimized, ATS-friendly format possible.

## 👤 Author

**Divya**

Final Year B.Tech – Artificial Intelligence & Data Science

GitHub:
https://github.com/Divya-AIPython

## 📄 License


This project is licensed under the MIT License. See the LICENSE file for details.


