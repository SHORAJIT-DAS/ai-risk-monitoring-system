# from fastapi import APIRouter
# from pydantic import BaseModel

# from models.sentiment_model import analyze_sentiment
# from services.alert_scoring import calculate_risk


# router = APIRouter()

# class IngestRequest(BaseModel):
#     entity: str
#     text: str


# @router.post("/ingest")
# def ingest(payload: IngestRequest):
#     sentiment = analyze_sentiment(payload.text)
#     risk = calculate_risk(sentiment, payload.entity)

#     return {
#         "entity": payload.entity,
#         "text": payload.text,
#         "sentiment": sentiment,
#         "risk_score": risk["risk_score"],
#         "risk_level": risk["risk_level"],
#         "message": "Ingested & Risk Evaluated Successfully"
#     }
