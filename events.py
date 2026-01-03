from fastapi import APIRouter, Query
from App.database.database import fetch_risk_events

router = APIRouter(prefix="/events", tags=["Events"])


@router.get("")
def get_events(limit: int = Query(50, ge=1, le=200)):
    """
    Fetch recent risk events from database
    """
    events = fetch_risk_events(limit)

    return {
        "count": len(events),
        "events": events
    }
