import sys
import os
import re
import pandas as pd
import joblib
import pdfkit
from pdfkit.configuration import Configuration
from jinja2 import Environment, FileSystemLoader

# Adjust system path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

# App Imports
from backend.utils.parsing import parse_resume, extract_experience
from backend.models.fraud_model import predict_fake_experience
from backend.models.fraud_rules import rule_check_experience
from backend.models.matching_engine import match_resume_to_job
from scraping.google_search import google_search
from scraping.company_verifier import verify_from_company_site

# Path to wkhtmltopdf
WKHTMLTOPDF_PATH = r"D:\New Setup\wkhtmltopdf\bin\wkhtmltopdf.exe"
config = Configuration(wkhtmltopdf=WKHTMLTOPDF_PATH)

# Report log path
REPORT_LOG = "reports/report_log.csv"

def log_report(summary_row):
    os.makedirs("reports", exist_ok=True)
    if os.path.exists(REPORT_LOG):
        df = pd.read_csv(REPORT_LOG)
    else:
        df = pd.DataFrame(columns=summary_row.keys())
    df = pd.concat([df, pd.DataFrame([summary_row])], ignore_index=True)
    df.to_csv(REPORT_LOG, index=False)

def run_full_analysis(pdf_path):
    parsed = parse_resume(pdf_path)
    name = parsed["name"]
    skills = parsed["skills"]
    education = parsed["education"]
    experience_raw = parsed["experience"]
    experience_strings = extract_experience(parsed)

    summary_row = {
        "Name": name,
        "Skills": ", ".join(skills),
        "Education": ", ".join(education),
        "Experience": ", ".join(experience_strings),
        "Match Score": 0,
        "Fraud Flags": 0,
        "PDF": pdf_path
    }

    # --- Matching ---
    dummy_job = "Hiring a Python backend developer with Django and data analysis experience."
    match_score = match_resume_to_job(" ".join(skills), dummy_job)
    summary_row["Match Score"] = match_score

    # --- Fraud Detection ---
    fraud_results = []
    fraud_count = 0
    for exp in experience_raw:
        company = exp.get("company_name", "N/A")
        title = exp.get("job_title", "N/A")
        years = exp.get("duration", "N/A")

        fraud_score = predict_fake_experience({
            "company": company,
            "title": title,
            "years": years
        })
        rule_flags = rule_check_experience({
            "company": company,
            "title": title,
            "years": years
        })
        is_flagged = fraud_score > 0.6 or len(rule_flags) > 0
        if is_flagged:
            fraud_count += 1

        fraud_results.append({
            "company": company,
            "fraud_score": round(fraud_score, 2),
            "rule_flags": rule_flags,
            "is_flagged": is_flagged
        })

    summary_row["Fraud Flags"] = fraud_count
    log_report(summary_row)

    # --- Report Rendering ---
    env = Environment(loader=FileSystemLoader("templates"))
    template = env.get_template("report_template.html")
    html_out = template.render(
        name=name,
        skills=skills,
        education=education,
        experience=experience_strings,
        verification=[],  # Optional for now
        fraud=fraud_results,
        match_score=match_score
    )

    # --- Generate PDF ---
    output_path = f"reports/{name}_report.pdf"
    os.makedirs("reports", exist_ok=True)
    pdfkit.from_string(html_out, output_path, configuration=config)

    return output_path, summary_row
