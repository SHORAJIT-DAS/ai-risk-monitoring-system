import sqlite3
from pathlib import Path
from datetime import datetime

# Absolute path to risk.db
DB_PATH = Path(__file__).resolve().parents[2] / "risk.db"


def get_connection():
    return sqlite3.connect(DB_PATH)


def insert_risk_event(entity, text, sentiment, risk_score, risk_level):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO risk_events
        (entity, text, sentiment, risk_score, risk_level, created_at)
        VALUES (?, ?, ?, ?, ?, ?)
    """, (
        entity,
        text,
        sentiment,
        risk_score,
        risk_level,
        datetime.utcnow().isoformat()
    ))

    conn.commit()
    conn.close()


def fetch_risk_events(limit: int):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT id, entity, text, sentiment, risk_score, risk_level, created_at
        FROM risk_events
        ORDER BY created_at DESC
        LIMIT ?
    """, (limit,))

    rows = cursor.fetchall()
    conn.close()

    events = []
    for row in rows:
        events.append({
            "id": row[0],
            "entity": row[1],
            "text": row[2],
            "sentiment": row[3],
            "risk_score": row[4],
            "risk_level": row[5],
            "created_at": row[6]
        })

    return events


def fetch_dashboard_summary():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(*) FROM risk_events")
    total = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM risk_events WHERE risk_level='HIGH'")
    high = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM risk_events WHERE risk_level='MEDIUM'")
    medium = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM risk_events WHERE risk_level='LOW'")
    low = cursor.fetchone()[0]

    conn.close()

    return {
        "total_events": total,
        "high_risk": high,
        "medium_risk": medium,
        "low_risk": low
    }
