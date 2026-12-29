from typing import Optional
from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session, joinedload

from app.database.connection import get_db
from app.models.models import User, Course, CareerCourse, Recommendation
from app.middleware.auth import get_current_user

router = APIRouter(prefix="/api/courses", tags=["Courses"])


@router.get("")
def list_courses(
    search: Optional[str] = Query(None),
    difficulty: Optional[str] = Query(None),
    platform: Optional[str] = Query(None),
    free_only: bool = Query(False),
    db: Session = Depends(get_db),
):
    courses = db.query(Course).order_by(Course.rating.desc(), Course.title.asc()).all()
    platforms = sorted(list({c.platform for c in courses}))
    results = []
    for c in courses:
        if difficulty and difficulty.lower() != "all" and c.difficulty.lower() != difficulty.lower():
            continue
        if platform and platform.lower() != "all" and c.platform.lower() != platform.lower():
            continue
        if free_only and not c.is_free:
            continue
        if search:
            q = search.lower().strip()
            hay = f"{c.title} {c.platform} {c.description} {' '.join(c.skill_tags or [])}".lower()
            if q not in hay:
                continue
        results.append({
            "id": c.id,
            "title": c.title,
            "platform": c.platform,
            "description": c.description,
            "difficulty": c.difficulty,
            "duration": c.duration,
            "url": c.url,
            "skill_tags": c.skill_tags or [],
            "is_free": c.is_free,
            "rating": float(c.rating),
        })
    return {"total": len(results), "platforms": platforms, "courses": results}


@router.get("/recommended")
def get_recommended_courses(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    recs = (
        db.query(Recommendation)
        .filter_by(user_id=current_user.id)
        .order_by(Recommendation.rank_position.asc())
        .limit(5)
        .all()
    )

    missing_skills = set()
    target_career_ids = set()
    career_reasons = {}

    for r in recs:
        target_career_ids.add(r.career_id)
        for m in (r.missing_skills or []):
            missing_skills.add(m["skill"].lower())

    career_courses = (
        db.query(CareerCourse)
        .options(joinedload(CareerCourse.course), joinedload(CareerCourse.career))
        .all()
    )

    course_map = {}
    for cc in career_courses:
        c = cc.course
        if not c:
            continue
        entry = course_map.setdefault(c.id, {
            "id": c.id,
            "title": c.title,
            "platform": c.platform,
            "description": c.description,
            "difficulty": c.difficulty,
            "duration": c.duration,
            "url": c.url,
            "skill_tags": c.skill_tags or [],
            "is_free": c.is_free,
            "rating": float(c.rating),
            "score": 0,
            "matched_missing_skills": [],
            "for_careers": [],
        })
        if cc.career_id in target_career_ids and cc.career:
            entry["score"] += 3
            if cc.career.title not in entry["for_careers"]:
                entry["for_careers"].append(cc.career.title)

    # Boost courses that cover missing skills
    for entry in course_map.values():
        tags_lower = [t.lower() for t in entry["skill_tags"]]
        hits = [t for t in entry["skill_tags"] if t.lower() in missing_skills]
        entry["matched_missing_skills"] = hits
        entry["score"] += len(hits) * 4
        if not recs:
            entry["score"] = float(entry["rating"])

    ranked = sorted(course_map.values(), key=lambda x: (x["score"], x["rating"]), reverse=True)
    return {
        "has_recommendations": bool(recs),
        "missing_skills_targeted": sorted(list(missing_skills))[:10],
        "courses": ranked[:12],
    }
