import joblib
import os
import re
import pandas as pd

model_path = os.path.join(os.path.dirname(__file__), "fraud_model.pkl")
model = joblib.load(model_path)

def parse_years(years_str):
    try:
        match = re.findall(r"\d{4}", years_str)
        if len(match) == 2:
            start, end = int(match[0]), int(match[1])
            return end - start
    except:
        pass
    return 0

def extract_features_single(entry):
    company = entry["company"].lower()
    title = entry["title"].lower()
    years = entry["years"]

    suspicious_companies = ["xyz corp", "abc solutions"]

    return pd.DataFrame([{
        "company_length": len(company),
        "has_intern": int("intern" in title),
        "duration_years": parse_years(years),
        "has_future_date": int("2026" in years or "2027" in years),
        "suspicious_company": int(company in suspicious_companies)
    }])

def predict_fake_experience(experience_entry: dict) -> float:
    features = extract_features_single(experience_entry)
    prob = model.predict_proba(features)[0][1]  # Probability of fraud
    return round(prob, 2)
