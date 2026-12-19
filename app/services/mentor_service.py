from sqlalchemy.orm import Session 
from app.models.mentor_insight import MentorInsight
import json
from app.services.gemini_service import generate_response

def update_mentor_insight(
        db: Session,
        user_id: int,
        insight_data: dict
):
    existing_insight = (
        db.query(MentorInsight)
        .filter(
            MentorInsight.user_id == user_id,
            MentorInsight.topic == insight_data["topic"]
        ).first()
    )

    if existing_insight:
        
        existing_insight.strength = insight_data["strength"],
        existing_insight.weakness = insight_data["weakness"],        
        existing_insight.confidence_score = insight_data["confidence_score"],
        existing_insight.next_topic = insight_data["next_topic"],        
        existing_insight.evidence = insight_data["evidence"]

        db.commit()
        db.refresh(existing_insight)
        return existing_insight

    else:
        new_insight = MentorInsight(
            user_id = user_id,
            topic = insight_data["topic"],
            strength = insight_data["strength"],
            weakness = insight_data["weakness"],
            confidence_score = insight_data["confidence_score"],
            next_topic = insight_data["next_topic"],
            evidence = insight_data["evidence"]
        )

    db.add(new_insight)
    db.commit()
    db.refresh(new_insight)

    return new_insight


def extract_mentor_insight(
        user_message: str,
        ai_response: str
):
    prompt = f"""

    User Message:
    {user_message}

    AI Response:
    {ai_response}

    Return ONLY valid JSON in exactly this format:

    {{
    "topic": "",
    "strength": "",
    "weakness": "",
    "confidence_score": 0,
    "next_topic": "",
    "evidence": ""
    }}

    Do not use numbered keys.
    Do not add markdown.
    Do not add explanations.
    Return JSON only.
    """

    response = generate_response(prompt)

    insight_data = json.loads(response)

    return insight_data

if __name__ == "__main__":
    
    result = extract_mentor_insight(
        "Explain JWT Authentication",
        "JWT authetication uses access tokens and refresh tokens to authenticate users"
        
    )

    print(result)

print("MentorInsight loaded")