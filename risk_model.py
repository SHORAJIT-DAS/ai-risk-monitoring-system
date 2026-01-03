# from sqlalchemy import Column, Integer, String, DateTime
# from datetime import datetime

# from App.database.database import Base


# class RiskRecord(Base):
#     __tablename__ = "risk_records"

#     id = Column(Integer, primary_key=True, index=True)
#     entity = Column(String, nullable=False)
#     text = Column(String, nullable=False)
#     sentiment = Column(String, nullable=False)
#     risk_score = Column(Integer, nullable=False)
#     risk_level = Column(String, nullable=False)
#     created_at = Column(DateTime, default=datetime.utcnow)
