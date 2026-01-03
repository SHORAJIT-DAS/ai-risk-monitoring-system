def calculate_risk(event):
    score = 0

    if event.failed_tx > 100:
        score += 30

    if event.api_anomaly:
        score += 25

    if event.model_confidence_drop:
        score += 20

    if event.complaints > 10:
        score += 15

    if event.manual_override:
        score += 10

    if score >= 80:
        level = "HIGH"
    elif score >= 40:
        level = "MEDIUM"
    else:
        level = "LOW"

    return score, level
