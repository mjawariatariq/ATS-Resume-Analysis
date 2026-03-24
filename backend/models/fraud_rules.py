# backend/models/fraud_rules.py

def rule_check_experience(exp):
    issues = []

    if "years" in exp:
        if "2025" in exp["years"]:  # future date
            issues.append("Future-dated experience.")

    if len(exp.get("company", "")) < 3:
        issues.append("Company name too short.")

    return issues
