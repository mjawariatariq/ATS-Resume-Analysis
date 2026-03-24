# backend/utils/notifications.py

import smtplib
from email.message import EmailMessage

def send_email(to_email, subject, body):
    EMAIL = "your_email@gmail.com"
    PASSWORD = "your_app_password"

    msg = EmailMessage()
    msg["Subject"] = subject
    msg["From"] = EMAIL
    msg["To"] = to_email
    msg.set_content(body)

    with smtplib.SMTP_SSL("smtp.gmail.com", 465) as smtp:
        smtp.login(EMAIL, PASSWORD)
        smtp.send_message(msg)


def extract_experience(parsed_resume):
    """
    Extracts experience entries from parsed_resume.
    Handles both string and dict formats safely.
    """
    if not isinstance(parsed_resume, dict):
        raise ValueError("Expected parsed_resume to be a dictionary.")

    experiences = parsed_resume.get("experience", [])
    extracted = []

    for exp in experiences:
        if isinstance(exp, dict):
            extracted.append({
                "company": exp.get("company_name", "N/A"),
                "title": exp.get("job_title", "N/A"),
                "years": exp.get("duration", "N/A")
            })
        elif isinstance(exp, str):
            # fallback for unstructured experience string
            extracted.append({
                "company": "N/A",
                "title": "N/A",
                "years": exp.strip()
            })
        else:
            extracted.append({
                "company": "N/A",
                "title": "N/A",
                "years": str(exp)
            })

    return extracted
import os

def parse_resume(file_path):
    """
    Parses a resume PDF file and extracts structured data.
    Returns a dictionary with keys: name, skills, experience, education.
    """
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"File {file_path} does not exist.")

    # Simulate parsing logic
    parsed_data = {
        "name": "John Doe",
        "skills": ["Python", "Django", "Data Analysis"],
        "experience": [
            {"company_name": "Tech Corp", "job_title": "Software Engineer", "duration": "2019-2022"},
            {"company_name": "Data Solutions", "job_title": "Data Analyst", "duration": "2022-2023"}
        ],
        "education": ["BSc Computer Science"]
    }

    return parsed_data
# Entry point for FastAPI backend.

