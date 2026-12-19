from pydantic import BaseModel
from datetime import datetime


class MentorInsightCreate(BaseModel):
    topic: str
    strength: str
    weakness: str
    confidence_score: int
    next_topic: str
    evidence: str


class MentorInsightResponse(MentorInsightCreate):
    id: int
    last_updated: datetime

    class Config:
        from_attributes = True