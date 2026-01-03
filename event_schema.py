from pydantic import BaseModel
from typing import List

class RiskEvent(BaseModel):
    id: int
    entity: str
    text: str
    sentiment: str
    risk_score: int
    risk_level: str
    created_at: str

class EventsResponse(BaseModel):
    count: int
    events: List[RiskEvent]
