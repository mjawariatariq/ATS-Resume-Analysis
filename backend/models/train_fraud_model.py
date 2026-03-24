import pandas as pd
import joblib
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report
import re

def parse_years(years_str):
    try:
        match = re.findall(r"\d{4}", years_str)
        if len(match) == 2:
            start, end = int(match[0]), int(match[1])
            return end - start
    except:
        pass
    return 0

def extract_features(data):
    features = []
    for item in data:
        company = item["company"].lower()
        title = item["title"].lower()
        years = item["years"]

        suspicious_companies = ["xyz corp", "abc solutions"]

        features.append({
            "company_length": len(company),
            "has_intern": int("intern" in title),
            "duration_years": parse_years(years),
            "has_future_date": int("2026" in years or "2027" in years),
            "suspicious_company": int(company in suspicious_companies)
        })
    return pd.DataFrame(features)

# --- Sample Training Data ---
# Label: 1 = fraud, 0 = legit
data = [
    {"company": "XYZ Corp", "title": "Intern", "years": "2023–2026", "label": 1},
    {"company": "ABC Solutions", "title": "Developer", "years": "2020–2021", "label": 1},
    {"company": "Google", "title": "Engineer", "years": "2018–2021", "label": 0},
    {"company": "Freelancer", "title": "Intern", "years": "2022–2025", "label": 1},
    {"company": "Turing", "title": "Developer", "years": "2019–2022", "label": 0},
]

labels = [x.pop("label") for x in data]
X = extract_features(data)
y = labels

# --- Train Model ---
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

# --- Evaluate ---
y_pred = model.predict(X_test)
print(classification_report(y_test, y_pred))

# --- Save ---
import os
save_path = os.path.join(os.path.dirname(__file__), "fraud_model.pkl")
joblib.dump(model, save_path)
