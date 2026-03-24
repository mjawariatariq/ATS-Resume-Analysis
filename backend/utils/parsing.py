def extract_experience(parsed_resume):
    """
    Converts structured experience into clean string list for summary and report.
    """
    experiences = parsed_resume.get("experience", [])
    extracted = []

    for exp in experiences:
        if isinstance(exp, dict):
            line = f"{exp.get('title', 'N/A')} at {exp.get('company_name', 'N/A')} ({exp.get('duration', 'N/A')})"
            extracted.append(line)
        elif isinstance(exp, str):
            extracted.append(exp.strip())
        else:
            extracted.append(str(exp))

    return extracted
import os

import fitz  # PyMuPDF
import re

def parse_resume(file_path):
    text = ""
    with fitz.open(file_path) as doc:
        for page in doc:
            text += page.get_text()

    name = extract_name(text)
    skills = extract_skills(text)
    education = extract_education(text)
    experience = extract_experience_from_text(text)

    return {
        "name": name,
        "skills": skills,
        "education": education,
        "experience": experience
    }

def extract_name(text):
    lines = text.split('\n')
    return lines[0].strip()  # usually the top line is the name

def extract_skills(text):
    skills_keywords = ["Python", "Java", "C++", "Django", "SQL", "HTML", "CSS", "JavaScript", "Data Analysis"]
    return [word for word in skills_keywords if word.lower() in text.lower()]

def extract_education(text):
    edu_keywords = ["BSc", "BS", "Bachelor", "MSc", "MS", "Masters", "PhD", "MBA"]
    lines = text.split("\n")
    return [line.strip() for line in lines if any(keyword.lower() in line.lower() for keyword in edu_keywords)]

def extract_experience_from_text(text):
    experience = []
    pattern = r"(?i)([A-Za-z &]+)\s*[-|–]\s*([A-Za-z ]+)\s*\(?(\d{4}.*?\d{4}|\d{4})\)?"
    matches = re.findall(pattern, text)
    for match in matches:
        company, title, duration = match
        experience.append({
            "company_name": company.strip(),
            "job_title": title.strip(),
            "duration": duration.strip()
        })
    return experience

def extract_skills(parsed_resume):
    """
    Converts structured skills into clean string list for summary and report.
    """
    skills = parsed_resume.get("skills", [])
    extracted = []

    for skill in skills:
        if isinstance(skill, dict):
            line = f"{skill.get('name', 'N/A')} ({skill.get('level', 'N/A')})"
            extracted.append(line)
        elif isinstance(skill, str):
            extracted.append(skill.strip())
        else:
            extracted.append(str(skill))

    return extracted
