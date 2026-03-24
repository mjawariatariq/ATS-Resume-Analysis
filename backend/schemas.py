# Defines Pydantic models (data validation schemas) for:

# Resume input

# Job descriptions

# Matching results

# API request/response formats

# backend/schemas.py

from pydantic import BaseModel
from typing import List, Dict

class ExperienceEntry(BaseModel):
    company: str
    title: str
    years: str

class ExperienceRequest(BaseModel):
    name: str
    experiences: List[ExperienceEntry]

class ExperienceResult(BaseModel):
    company: str
    verified_linkedin: bool
    verified_google: bool
    verified_company_site: bool
    confidence_score: int


# backend/schemas.py

from pydantic import BaseModel

class MatchRequest(BaseModel):
    resume_text: str
    job_description: str

class MatchResponse(BaseModel):
    match_score: int


# backend/schemas.py

from pydantic import BaseModel
from typing import List

class FraudExperience(BaseModel):
    company: str
    title: str
    years: str

class FraudCheckRequest(BaseModel):
    experiences: List[FraudExperience]

class FraudCheckEntry(BaseModel):
    company: str
    title: str
    years: str
    fraud_score: float
    rule_flags: List[str]
    is_flagged: bool

class FraudCheckResponse(BaseModel):
    results: List[FraudCheckEntry]


# backend/schemas.py

class InterviewRequest(BaseModel):
    candidate_email: str
    interviewer_email: str
    date_time: str  # ISO format

class InterviewResponse(BaseModel):
    event_link: str
