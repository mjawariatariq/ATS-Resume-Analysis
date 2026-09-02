# AI Resume Analysis & Recruitment System

An AI-powered **Resume Analysis and Recruitment System** built with **FastAPI, Streamlit, Machine Learning, NLP, and Google APIs**. The system analyzes resumes, matches candidates against job descriptions, detects potentially fraudulent experience, verifies employment information, generates PDF reports, and supports interview scheduling through Google Calendar.

## Features

- **Resume Parsing** — Extracts candidate name, skills, education, and work experience from PDF resumes.
- **Job Matching** — Calculates resume-to-job similarity using **TF-IDF and cosine similarity**.
- **Fraud Detection** — Uses a **Random Forest classifier** and rule-based checks to identify suspicious work experience.
- **Experience Verification** — Searches Google and company websites to verify employment information.
- **Candidate Ranking** — Ranks multiple resumes based on their job-matching scores.
- **PDF Reports** — Generates detailed resume analysis reports using Jinja2 templates and `pdfkit`.
- **Admin Dashboard** — Displays candidate analysis results with filters for match scores and fraud flags.
- **Interview Scheduling** — Creates Google Calendar interview events and sends email notifications.
- **REST API** — Provides FastAPI endpoints for verification, fraud detection, matching, and scheduling.
- **Multiple Resume Uploads** — Allows recruiters to analyze multiple PDF resumes from the Streamlit interface.

## System Architecture

```text
                    ┌──────────────────────┐
                    │     Streamlit UI     │
                    │  Upload / Dashboard  │
                    └──────────┬───────────┘
                               │
                               ▼
                    ┌──────────────────────┐
                    │      FastAPI API     │
                    │   Backend Services   │
                    └──────────┬───────────┘
                               │
          ┌────────────────────┼────────────────────┐
          ▼                    ▼                    ▼
   Resume Parsing        Job Matching        Fraud Detection
   PyMuPDF / NLP        TF-IDF + Cosine     ML + Rules
          │                    │                    │
          └────────────────────┼────────────────────┘
                               ▼
                    ┌──────────────────────┐
                    │   Analysis Report    │
                    │   PDF + CSV Logs     │
                    └──────────┬───────────┘
                               │
                 ┌─────────────┴─────────────┐
                 ▼                           ▼
          Google Search              Google Calendar
          Verification               Interview Scheduling
```

## Core Components

### 1. Resume Parsing

The system extracts structured information from uploaded PDF resumes using **PyMuPDF**.

Extracted information includes:

- Candidate name
- Skills
- Education
- Work experience
- Job titles
- Companies
- Employment duration

Example:

```text
Resume PDF
   ↓
Text Extraction
   ↓
Name / Skills / Education / Experience
   ↓
Structured Resume Data
```

### 2. Job Matching

The matching engine compares resume content with a job description using **TF-IDF vectorization** and **cosine similarity**.

```python
score = match_resume_to_job(
    resume_text,
    job_description
)
```

The similarity value is converted into a percentage:

```text
0%   → No significant match
50%  → Moderate match
80%  → Strong match
100% → Very high similarity
```

### 3. Fraud Detection

The system combines machine learning with rule-based validation.

The Random Forest model uses features such as:

- Company name length
- Whether the title contains "intern"
- Employment duration
- Future-dated experience
- Suspicious company names

Example features:

```text
company_length
has_intern
duration_years
has_future_date
suspicious_company
```

The model returns a fraud probability between `0` and `1`.

```text
0.00 ─────────────── 1.00
Low Fraud          High Fraud
```

Experience is flagged when:

```python
fraud_score > 0.6
```

or when rule-based checks detect an issue.

### 4. Rule-Based Fraud Checks

Additional validation rules detect suspicious information such as:

- Future-dated experience
- Extremely short company names

Example:

```text
Future-dated experience.
Company name too short.
```

### 5. Experience Verification

The verification module checks candidate experience using:

- Google Custom Search
- LinkedIn search results
- Company websites

A confidence score is calculated from the verification sources:

```text
LinkedIn verification    → +40
Google verification      → +30
Company website          → +30
```

Maximum confidence:

```text
100%
```

### 6. Candidate Reports

After analysis, the system generates a PDF report containing:

- Candidate information
- Skills
- Education
- Experience
- Fraud detection results
- Job matching score
- Verification information

Reports are stored inside:

```text
reports/
```

A CSV log is also maintained:

```text
reports/report_log.csv
```

## Streamlit Dashboard

The Streamlit interface contains three main sections:

### Upload & Analyze

Recruiters can upload multiple PDF resumes and run the complete analysis pipeline.

```text
Upload Resume
      ↓
Parse Resume
      ↓
Job Matching
      ↓
Fraud Detection
      ↓
Generate Report
      ↓
Download PDF
```

### Admin Dashboard

The dashboard provides:

- Candidate records
- Match score filtering
- Fraud flag filtering
- Previous report downloads

### Interview Scheduling

Recruiters can enter:

- Candidate email
- Interviewer email
- Interview date
- Interview time

The system then creates a Google Calendar event and sends an email notification.

## API Endpoints

### Match Resume

```http
POST /api/match-resume
```

Compares a resume with a job description.

Request:

```json
{
  "resume_text": "Python Django developer...",
  "job_description": "Looking for a Python backend developer..."
}
```

Response:

```json
{
  "match_score": 82
}
```

### Fraud Detection

```http
POST /api/check-fraud
```

Analyzes candidate experience for suspicious information.

### Experience Verification

```http
POST /api/verify-experience
```

Attempts to verify candidate employment information through external sources.

### Schedule Interview

```http
POST /api/schedule-interview
```

Creates a Google Calendar interview event and sends an email notification.

## Project Structure

```text
resume-analysis-system/
│
├── backend/
│   ├── main.py
│   ├── schemas.py
│   │
│   ├── models/
│   │   ├── fraud_model.py
│   │   ├── fraud_rules.py
│   │   ├── fraud_model.pkl
│   │   └── matching_engine.py
│   │
│   ├── routes/
│   │   ├── fraud_detection.py
│   │   ├── matching.py
│   │   ├── scheduling.py
│   │   └── verification.py
│   │
│   └── utils/
│       ├── parsing.py
│       ├── google_calendar.py
│       └── notifications.py
│
├── scraping/
│   ├── google_search.py
│   └── company_verifier.py
│
├── templates/
│   └── report_template.html
│
├── reports/
│   └── report_log.csv
│
├── training/
│   └── train_fraud_model.py
│
├── streamlit/
│   └── app.py
│
├── utils.py
├── requirements.txt
├── .env
├── .gitignore
└── README.md
```

## Tech Stack

| Category | Technology |
|---|---|
| Frontend | Streamlit |
| Backend | FastAPI |
| Language | Python |
| Resume Parsing | PyMuPDF |
| NLP | NLTK, Scikit-learn |
| Job Matching | TF-IDF, Cosine Similarity |
| Fraud Detection | Random Forest |
| Data Processing | Pandas, NumPy |
| Web Scraping | Requests, BeautifulSoup |
| Search | Google Custom Search API |
| Scheduling | Google Calendar API |
| Email | SMTP |
| PDF Reports | Jinja2, pdfkit |
| Validation | Pydantic |
| Model Storage | Joblib |

## Installation

Clone the repository and navigate into the project:

```bash
git clone <repository-url>
cd resume-analysis-system
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Environment Configuration

Store API keys and credentials in environment variables rather than directly inside Python files.

Example:

```env
GOOGLE_API_KEY=your_google_api_key
SEARCH_ENGINE_ID=your_search_engine_id
EMAIL_ADDRESS=your_email
EMAIL_APP_PASSWORD=your_app_password
```

Add sensitive files to `.gitignore`:

```gitignore
.env
google_credentials.json
*.pkl
__pycache__/
reports/
```

## Running the Backend

Start the FastAPI server:

```bash
uvicorn backend.main:app --reload
```

The API will be available locally at:

```text
http://127.0.0.1:8000
```

FastAPI documentation:

```text
http://127.0.0.1:8000/docs
```

## Running the Streamlit App

Start the Streamlit dashboard:

```bash
streamlit run streamlit/app.py
```

The application provides the recruiter-facing interface for:

- Resume uploads
- Candidate analysis
- Fraud detection
- Candidate filtering
- Report downloads
- Interview scheduling

## Analysis Workflow

```text
Candidate Resume
       ↓
PDF Text Extraction
       ↓
Resume Parsing
       ↓
┌──────┴─────────┐
│                │
▼                ▼
Job Matching   Experience Analysis
│                │
▼           ┌────┴────┐
Match Score  ▼         ▼
          ML Model   Rule Checks
              │         │
              └────┬────┘
                   ▼
             Fraud Score
                   │
                   ▼
            Analysis Report
                   │
          ┌────────┴────────┐
          ▼                 ▼
       PDF Report       CSV Dashboard
```

## Machine Learning Model

The fraud detection model is trained using a Random Forest classifier.

Training workflow:

```text
Training Data
     ↓
Feature Extraction
     ↓
Train/Test Split
     ↓
Random Forest
     ↓
Model Evaluation
     ↓
fraud_model.pkl
```

The trained model is loaded using Joblib:

```python
model = joblib.load("fraud_model.pkl")
```

## Important Notes

This project is a prototype recruitment analysis system. The current implementation uses a small sample dataset for fraud-model training, so the model should **not be treated as a production-grade fraud detector without a larger, representative dataset and proper validation**.

Similarly, the job matching module currently uses TF-IDF similarity rather than a transformer/BERT-based semantic matching model.

For production deployment, recommended improvements include:

- Larger fraud-detection training dataset
- Transformer-based resume/job embeddings
- Better resume section extraction
- Database integration
- Authentication and authorization
- Background processing for large resume batches
- Robust company verification
- API rate-limit handling
- Proper secrets management
- Comprehensive unit and integration tests
- Human review for fraud decisions

## Future Improvements

- **Semantic Job Matching** using Sentence Transformers
- **LLM-powered Resume Analysis**
- **ATS Compatibility Scoring**
- **Candidate Ranking System**
- **Automated Job Recommendation**
- **Advanced Fraud Detection**
- **Company Database Verification**
- **PostgreSQL/MongoDB integration**
- **Recruiter authentication**
- **Role-based access control**
- **Email and WhatsApp notifications**
- **Cloud deployment**
- **Analytics and recruitment metrics**

## Security

API keys, email credentials, Google service-account credentials, and other secrets should never be committed to GitHub.

Use environment variables or a secure secrets manager instead.

> Never expose Google API keys, Gmail app passwords, or `google_credentials.json` in the repository.

## License

This project is intended for educational, research, and prototype recruitment automation purposes.
