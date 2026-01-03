from pydantic import BaseModel

class RiskEvent(BaseModel):
    bank: str
    failed_tx: int
    api_anomaly: bool
    model_confidence_drop: bool
    complaints: int
    manual_override: bool
