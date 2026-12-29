from datetime import datetime
from typing import Optional
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from app.database.connection import get_db
from app.models.models import User, Career, Roadmap, RoadmapProgress, Recommendation
from app.schemas.schemas import RoadmapProgressUpdate
from app.middleware.auth import get_current_user

router = APIRouter(prefix="/api/roadmap", tags=["Roadmap"])


@router.get("")
def get_roadmap(
    career_id: Optional[int] = Query(None),
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    # Pick requested career, else user's top recommended career, else Data Analyst, else first career
    target_career = None
    if career_id:
        target_career = db.query(Career).filter_by(id=career_id).first()
    if not target_career:
        top_rec = (
            db.query(Recommendation)
            .filter_by(user_id=current_user.id)
            .order_by(Recommendation.rank_position.asc())
            .first()
        )
        if top_rec:
            target_career = db.query(Career).filter_by(id=top_rec.career_id).first()
    if not target_career:
        target_career = db.query(Career).filter_by(slug="data-analyst").first() or db.query(Career).first()

    if not target_career:
        raise HTTPException(status_code=404, detail="No careers available")

    steps = (
        db.query(Roadmap)
        .filter_by(career_id=target_career.id)
        .order_by(Roadmap.step_number.asc())
        .all()
    )
    step_ids = [s.id for s in steps]
    progress_map = {
        p.roadmap_id: p
        for p in db.query(RoadmapProgress)
        .filter(
            RoadmapProgress.user_id == current_user.id,
            RoadmapProgress.roadmap_id.in_(step_ids),
        )
        .all()
    } if step_ids else {}

    serialized_steps = []
    completed_count = 0
    for s in steps:
        prog = progress_map.get(s.id)
        done = bool(prog and prog.completed)
        if done:
            completed_count += 1
        serialized_steps.append({
            "id": s.id,
            "step_number": s.step_number,
            "title": s.title,
            "description": s.description,
            "estimated_duration": s.estimated_duration,
            "phase": s.phase,
            "completed": done,
            "completed_at": prog.completed_at.isoformat() if prog and prog.completed_at else None,
            "notes": prog.notes if prog else "",
        })

    total = len(steps)
    available_careers = [
        {"id": c.id, "title": c.title, "category": c.category}
        for c in db.query(Career).order_by(Career.title.asc()).all()
    ]

    return {
        "career": {
            "id": target_career.id,
            "title": target_career.title,
            "category": target_career.category,
            "short_description": target_career.short_description,
        },
        "total_steps": total,
        "completed_steps": completed_count,
        "progress_percentage": round((completed_count / total) * 100) if total else 0,
        "steps": serialized_steps,
        "available_careers": available_careers,
    }


@router.put("/progress")
def update_roadmap_progress(
    payload: RoadmapProgressUpdate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    step = db.query(Roadmap).filter_by(id=payload.roadmap_id).first()
    if not step:
        raise HTTPException(status_code=404, detail="Roadmap step not found")

    prog = db.query(RoadmapProgress).filter_by(
        user_id=current_user.id,
        roadmap_id=payload.roadmap_id,
    ).first()
    if prog:
        prog.completed = payload.completed
        prog.completed_at = datetime.utcnow() if payload.completed else None
        if payload.notes is not None:
            prog.notes = payload.notes
    else:
        prog = RoadmapProgress(
            user_id=current_user.id,
            roadmap_id=payload.roadmap_id,
            completed=payload.completed,
            completed_at=datetime.utcnow() if payload.completed else None,
            notes=payload.notes,
        )
        db.add(prog)

    db.commit()

    # Recompute progress for this career
    all_step_ids = [r.id for r in db.query(Roadmap.id).filter_by(career_id=step.career_id).all()]
    done_count = db.query(RoadmapProgress).filter(
        RoadmapProgress.user_id == current_user.id,
        RoadmapProgress.roadmap_id.in_(all_step_ids),
        RoadmapProgress.completed == True,
    ).count()

    total = len(all_step_ids)
    return {
        "roadmap_id": payload.roadmap_id,
        "completed": payload.completed,
        "completed_steps": done_count,
        "total_steps": total,
        "progress_percentage": round((done_count / total) * 100) if total else 0,
    }
