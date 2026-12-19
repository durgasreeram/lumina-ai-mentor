from sqlalchemy import Column, Integer, String, ForeignKey, DateTime
from datetime import datetime
from app.database.database import Base


class MentorInsight(Base):

    __tablename__ = "mentor_insights"

    id = Column(Integer, primary_key=True, index=True)

    user_id = Column(
        Integer,
        ForeignKey("users.id"),
        index=True
    )

    topic = Column(String(100))

    strength = Column(String(255))

    weakness = Column(String(255))

    confidence_score = Column(Integer)

    next_topic = Column(String(100))

    evidence = Column(String(500))

    last_updated = Column(
        DateTime,
        default=datetime.utcnow,
        onupdate=datetime.utcnow
    )