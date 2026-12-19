from app.models.learning_profile import LearningProfile
from app.schemas.learning_profile import LearningProfileCreate, LearningProfileResponse 

from fastapi import Depends, HTTPException, APIRouter
from sqlalchemy.orm import Session

from app.database.database import get_db
from app.utils.dependencies import get_current_user


router = APIRouter(
    prefix="/profile",
    tags=["Learning Profile"]
)

@router.post(
    "/",
    response_model = LearningProfileResponse
)
def create_profile(
    profile: LearningProfileCreate,
    current_user = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    existing_profile = (
        db.query(LearningProfile)
        .filter(
            LearningProfile.user_id == current_user.id
        )
    ).first()

    if existing_profile:
        raise HTTPException(
            status_code=400,
            detail="Profile alr exists"
        )
    
    new_profile = LearningProfile(
        user_id = current_user.id,
        learning_goal = profile.learning_goal,
        target_role=profile.target_role,
        experience_level=profile.experience_level,
        current_topic=profile.current_topic,
        study_hours_per_week=profile.study_hours_per_week,
        learning_style=profile.learning_style,
        biggest_challenge=profile.biggest_challenge
    )

    db.add(new_profile)
    db.commit()
    db.refresh(new_profile)

    return new_profile


@router.get(
    "/",
    response_model = LearningProfileResponse
)
def get_profile(
    current_user = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    profile = (
        db.query(LearningProfile)
        .filter(
            LearningProfile.user_id == current_user.id
        )
        .first()
    )

    if not profile:
        raise HTTPException(
            status_code=404,
            detail="Profile not found"
        )
    
    return profile

@router.put(
    "/",
    response_model = LearningProfileResponse
)

def update_profile(
    profile: LearningProfileCreate,
    current_user = Depends(get_current_user),
    db: Session = Depends(get_db),
    
):
    existing_profile = (
        db.query(LearningProfile)
        .filter(
            LearningProfile.user_id == current_user.id
        )
        .first()
    )

    if not existing_profile:
        raise HTTPException(
            status_code=404,
            detail="profile not found"
        )
    
    existing_profile.learning_goal = profile.learning_goal
    existing_profile.target_role = profile.target_role
    existing_profile.experience_level = profile.experience_level
    existing_profile.current_topic = profile.current_topic
    existing_profile.study_hours_per_week = profile.study_hours_per_week
    existing_profile.learning_style = profile.learning_style
    existing_profile.biggest_challenge = profile.biggest_challenge


    db.commit()
    db.refresh(existing_profile)

    return existing_profile
    