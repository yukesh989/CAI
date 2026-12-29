from datetime import datetime
from typing import Dict
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database.connection import get_db
from app.models.models import User, StudentProfile, AssessmentQuestion, AssessmentAnswer
from app.schemas.schemas import AssessmentSubmitRequest
from app.middleware.auth import get_current_user
from app.ml.recommender import TRAIT_DIMENSIONS
from app.services.recommendation_service import run_and_store_recommendations

router = APIRouter(prefix="/api/assessment", tags=["Assessment"])


@router.get("/questions")
def get_questions(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    questions = (
        db.query(AssessmentQuestion)
        .filter_by(is_active=True)
        .order_by(AssessmentQuestion.display_order.asc(), AssessmentQuestion.id.asc())
        .all()
    )
    prev_answers = {
        a.question_id: a.selected_option
        for a in db.query(AssessmentAnswer).filter_by(user_id=current_user.id).all()
    }
    return {
        "total": len(questions),
        "questions": [
            {
                "id": q.id,
                "question_text": q.question_text,
                "dimension": q.dimension,
                "display_order": q.display_order,
                "options": [
                    {"label": opt.get("label"), "value": opt.get("value")}
                    for opt in (q.options_json or [])
                ],
                "selected_option": prev_answers.get(q.id),
            }
            for q in questions
        ],
    }


@router.post("/submit")
def submit_assessment(
    payload: AssessmentSubmitRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    questions = {
        q.id: q
        for q in db.query(AssessmentQuestion).filter_by(is_active=True).all()
    }
    if not questions:
        raise HTTPException(status_code=400, detail="No assessment questions available")

    trait_totals: Dict[str, float] = {d: 0.0 for d in TRAIT_DIMENSIONS}
    trait_counts: Dict[str, int] = {d: 0 for d in TRAIT_DIMENSIONS}

    db.query(AssessmentAnswer).filter_by(user_id=current_user.id).delete()

    now = datetime.utcnow()
    answered_count = 0
    for item in payload.answers:
        q = questions.get(item.question_id)
        if not q:
            continue
        selected_opt = next(
            (o for o in (q.options_json or []) if str(o.get("value")).upper() == item.selected_option.upper()),
            None,
        )
        if not selected_opt:
            continue

        scores = selected_opt.get("scores", {})
        avg_score = sum(scores.values()) / len(scores) if scores else 3.0

        db.add(AssessmentAnswer(
            user_id=current_user.id,
            question_id=q.id,
            selected_option=item.selected_option.upper(),
            score_value=round(avg_score, 2),
            submitted_at=now,
        ))
        answered_count += 1

        for trait, val in scores.items():
            if trait in trait_totals:
                trait_totals[trait] += float(val)
                trait_counts[trait] += 1

    if answered_count == 0:
        raise HTTPException(status_code=400, detail="No valid answers provided")

    # Normalize each trait dimension to 0..100
    summary = {}
    for d in TRAIT_DIMENSIONS:
        if trait_counts[d] > 0:
            mean_val = trait_totals[d] / trait_counts[d]  # 1..5 scale
            summary[d] = round((mean_val / 5.0) * 100, 1)
        else:
            summary[d] = 50.0

    profile = db.query(StudentProfile).filter_by(user_id=current_user.id).first()
    if not profile:
        profile = StudentProfile(user_id=current_user.id)
        db.add(profile)
    profile.assessment_completed = True
    profile.assessment_summary = summary
    db.commit()

    # Automatically refresh ML recommendations with new assessment results
    recs = run_and_store_recommendations(db, current_user.id, top_k=5)

    # Identify top 3 dominant traits
    sorted_traits = sorted(summary.items(), key=lambda x: x[1], reverse=True)
    top_strengths = [t[0].replace("_", " ").title() for t in sorted_traits[:3]]

    return {
        "message": "Assessment submitted and career profile generated successfully!",
        "answered_count": answered_count,
        "trait_profile": summary,
        "top_strengths": top_strengths,
        "recommendations": recs,
    }


@router.get("/results")
def get_assessment_results(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    profile = db.query(StudentProfile).filter_by(user_id=current_user.id).first()
    if not profile or not profile.assessment_completed:
        return {"completed": False, "trait_profile": None, "top_strengths": []}

    summary = profile.assessment_summary or {}
    sorted_traits = sorted(summary.items(), key=lambda x: x[1], reverse=True)
    return {
        "completed": True,
        "trait_profile": summary,
        "top_strengths": [t[0].replace("_", " ").title() for t in sorted_traits[:3]],
    }
