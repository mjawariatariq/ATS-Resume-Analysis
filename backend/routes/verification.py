# Verifies user credentials or company authenticity.

# Could link to scraping scripts or LinkedIn validation.

# backend/routes/verification.py

from fastapi import APIRouter
from backend.schemas import ExperienceRequest, ExperienceResult
from scraping.google_search import google_search
from scraping.company_verifier import verify_from_company_site

router = APIRouter()

@router.post("/verify-experience", response_model=list[ExperienceResult])
def verify_experience(request: ExperienceRequest):
    name = request.name
    results = []

    for exp in request.experiences:
        query = f'"{name}" "{exp.company}" site:linkedin.com/in'
        linkedin_results = google_search(query)
        verified_linkedin = len(linkedin_results) > 0

        general_query = f'"{name}" "{exp.company}"'
        google_results = google_search(general_query)
        verified_google = len(google_results) > 0

        company_site_url = f"https://www.{exp.company.lower().replace(' ', '')}.com"
        verified_company_site = verify_from_company_site(company_site_url, name)

        confidence_score = 0
        if verified_linkedin: confidence_score += 40
        if verified_google: confidence_score += 30
        if verified_company_site: confidence_score += 30

        results.append({
            "company": exp.company,
            "verified_linkedin": verified_linkedin,
            "verified_google": verified_google,
            "verified_company_site": verified_company_site,
            "confidence_score": confidence_score
        })

    return results
