# Core route for job-resume matching.

# Calls preprocessing + BERT model to return ranked jobs or resume scores.

# backend/routes/matching.py

from fastapi import APIRouter
from backend.schemas import MatchRequest, MatchResponse
from backend.models.matching_engine import match_resume_to_job

router = APIRouter()

@router.post("/match-resume", response_model=MatchResponse)
def match_resume(data: MatchRequest):
    score = match_resume_to_job(data.resume_text, data.job_description)
    return {"match_score": score}
