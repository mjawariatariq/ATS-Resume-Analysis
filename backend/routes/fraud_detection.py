# Checks for fraudulent resumes or job postings.

# May integrate ML models for fraud detection.

# backend/routes/fraud_detection.py

from fastapi import APIRouter
from backend.schemas import FraudCheckRequest, FraudCheckResponse
from backend.models.fraud_model import predict_fake_experience
from backend.models.fraud_rules import rule_check_experience

router = APIRouter()

@router.post("/check-fraud", response_model=FraudCheckResponse)
def check_fraud(data: FraudCheckRequest):
    results = []

    for exp in data.experiences:
        model_score = predict_fake_experience(exp)
        rules = rule_check_experience(exp)
        flagged = model_score > 0.6 or len(rules) > 0

        results.append({
            "company": exp["company"],
            "title": exp["title"],
            "years": exp["years"],
            "fraud_score": round(model_score, 2),
            "rule_flags": rules,
            "is_flagged": flagged
        })

    return {"results": results}
