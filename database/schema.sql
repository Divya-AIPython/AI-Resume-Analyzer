CREATE DATABASE resume_analyzer;

USE resume_analyzer;

CREATE TABLE resumes (
    resume_id INT AUTO_INCREMENT PRIMARY KEY,
    candidate_name VARCHAR(100),
    email VARCHAR(100),
    phone VARCHAR(20),
    uploaded_file VARCHAR(255),
    resume_text LONGTEXT,
    upload_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE job_descriptions (
    job_id INT AUTO_INCREMENT PRIMARY KEY,
    company_name VARCHAR(100),
    job_title VARCHAR(100),
    job_description LONGTEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE analysis_results (
    analysis_id INT AUTO_INCREMENT PRIMARY KEY,
    resume_id INT,
    job_id INT,
    ats_score DECIMAL(5,2),
    matching_skills TEXT,
    missing_skills TEXT,
    ai_suggestions LONGTEXT,
    analyzed_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (resume_id) REFERENCES resumes(resume_id),
    FOREIGN KEY (job_id) REFERENCES job_descriptions(job_id)
);

use resume_analyzer;
show tables;
CREATE DATABASE IF NOT EXISTS resume_analyzer;
USE resume_analyzer;

CREATE TABLE IF NOT EXISTS users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(255) UNIQUE NOT NULL,
    password_hash VARCHAR(255) NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);