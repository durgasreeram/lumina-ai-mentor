from pydantic import BaseModel


class LearningProfileCreate(BaseModel):
    learning_goal: str
    target_role: str
    experience_level: str
    current_topic: str
    study_hours_per_week: int
    learning_style: str
    biggest_challenge: str


class LearningProfileResponse(LearningProfileCreate):
    id: int

    class Config:
        from_attributes = True