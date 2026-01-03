def calculate_risk(sentiment: str, entity: str) -> dict:
    base_score = 20

    if sentiment == "Negative":
        base_score += 60
    elif sentiment == "Neutral":
        base_score += 30
    else:
        base_score += 10

    # Simple entity-based boost (demo logic)
    if entity.lower() in ["bank", "government", "company", "abc bank"]:
        base_score += 10

    if base_score >= 70:
        level = "HIGH"
    elif base_score >= 40:
        level = "MEDIUM"
    else:
        level = "LOW"

    return {
        "risk_score": min(base_score, 100),
        "risk_level": level
    }
