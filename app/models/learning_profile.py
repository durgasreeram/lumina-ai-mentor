from sqlalchemy import Column, Integer, String, ForeignKey
from app.database.database import Base


class LearningProfile(Base):

    __tablename__ = "learning_profiles"

    id = Column(Integer, primary_key=True, index=True)

    user_id = Column(
        Integer,
        ForeignKey("users.id"),
        unique=True,
        index=True
    )

    learning_goal = Column(String(100))

    target_role = Column(String(100))

    experience_level = Column(String(50))

    current_topic = Column(String(100))

    study_hours_per_week = Column(Integer)

    learning_style = Column(String(100))

    biggest_challenge = Column(String(255))