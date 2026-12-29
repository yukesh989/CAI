from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database.connection import get_db
from app.models.models import User
from app.middleware.auth import get_current_user
from app.services.recommendation_service import (
    run_and_store_recommendations, get_enriched_recommendations, get_skill_gap_report
)

router = APIRouter(prefix="/api/recommendations", tags=["Recommendations"])


@router.post("/generate")
def generate_recommendations(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    recs = run_and_store_recommendations(db, current_user.id, top_k=5)
    return {
        "message": "Top 5 personalized career recommendations generated using weighted ML matching.",
        "weights": {
            "skills": 35,
            "interests": 25,
            "education": 15,
            "assessment": 15,
            "preferences": 10,
        },
        "recommendations": recs,
    }


@router.get("")
def get_recommendations(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    recs = get_enriched_recommendations(db, current_user.id)
    return {
        "weights": {
            "skills": 35,
            "interests": 25,
            "education": 15,
            "assessment": 15,
            "preferences": 10,
        },
        "recommendations": recs,
    }


@router.get("/skill-gap/{career_id}")
def get_skill_gap(
    career_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    report = get_skill_gap_report(db, current_user, career_id)
    if not report:
        raise HTTPException(status_code=404, detail="Career not found")
    return report
