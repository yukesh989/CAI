from typing import Optional
from datetime import datetime
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session, joinedload

from app.database.connection import get_db
from app.models.models import (
    User, Career, CareerSkill, CareerCourse, SavedCareer, RecentlyViewedCareer
)
from app.middleware.auth import get_optional_user

router = APIRouter(prefix="/api/careers", tags=["Careers"])


def _serialize_career(c: Career, saved_ids: set, include_details: bool = False) -> dict:
    base = {
        "id": c.id,
        "title": c.title,
        "slug": c.slug,
        "category": c.category,
        "short_description": c.short_description,
        "education_requirements": c.education_requirements,
        "salary_min": c.salary_min,
        "salary_max": c.salary_max,
        "salary_currency": c.salary_currency,
        "growth_outlook": c.growth_outlook,
        "demand_score": c.demand_score,
        "interest_tags": c.interest_tags or [],
        "work_environments": c.work_environments or [],
        "is_saved": c.id in saved_ids,
        "required_skills": [
            {
                "id": cs.skill.id,
                "name": cs.skill.name,
                "category": cs.skill.category,
                "importance": float(cs.importance),
                "required_level": cs.required_level,
                "is_core": cs.is_core,
            }
            for cs in c.career_skills
            if cs.skill
        ],
    }
    if include_details:
        base.update({
            "description": c.description,
            "growth_description": c.growth_description,
            "responsibilities": c.responsibilities or [],
            "preferred_degrees": c.preferred_degrees or [],
            "trait_profile": c.trait_profile or {},
            "courses": [
                {
                    "id": cc.course.id,
                    "title": cc.course.title,
                    "platform": cc.course.platform,
                    "description": cc.course.description,
                    "difficulty": cc.course.difficulty,
                    "duration": cc.course.duration,
                    "url": cc.course.url,
                    "is_free": cc.course.is_free,
                    "rating": float(cc.course.rating),
                }
                for cc in c.career_courses
                if cc.course
            ],
        })
    return base


@router.get("")
def list_careers(
    search: Optional[str] = Query(None),
    category: Optional[str] = Query(None),
    skill: Optional[str] = Query(None),
    current_user: Optional[User] = Depends(get_optional_user),
    db: Session = Depends(get_db),
):
    saved_ids = set()
    if current_user:
        saved_ids = {s.career_id for s in db.query(SavedCareer.career_id).filter_by(user_id=current_user.id).all()}

    careers = (
        db.query(Career)
        .options(joinedload(Career.career_skills).joinedload(CareerSkill.skill))
        .order_by(Career.demand_score.desc(), Career.title.asc())
        .all()
    )

    categories = sorted(list({c.category for c in careers}))
    results = []
    for c in careers:
        if category and category.lower() != "all" and c.category.lower() != category.lower():
            continue
        if search:
            q = search.lower().strip()
            hay = f"{c.title} {c.category} {c.short_description} {' '.join(cs.skill.name for cs in c.career_skills if cs.skill)}".lower()
            if q not in hay:
                continue
        if skill and skill.lower() != "all":
            sk_names = {cs.skill.name.lower() for cs in c.career_skills if cs.skill}
            if skill.lower() not in sk_names:
                continue
        results.append(_serialize_career(c, saved_ids, include_details=False))

    return {
        "total": len(results),
        "categories": categories,
        "careers": results,
    }


@router.get("/compare")
def compare_careers(
    ids: str = Query(..., description="Comma-separated career IDs, e.g., 1,2,3"),
    current_user: Optional[User] = Depends(get_optional_user),
    db: Session = Depends(get_db),
):
    try:
        id_list = [int(x.strip()) for x in ids.split(",") if x.strip()][:4]
    except ValueError:
        raise HTTPException(status_code=400, detail="Invalid career IDs")

    saved_ids = set()
    if current_user:
        saved_ids = {s.career_id for s in db.query(SavedCareer.career_id).filter_by(user_id=current_user.id).all()}

    careers = (
        db.query(Career)
        .options(
            joinedload(Career.career_skills).joinedload(CareerSkill.skill),
            joinedload(Career.career_courses).joinedload(CareerCourse.course),
        )
        .filter(Career.id.in_(id_list))
        .all()
    )
    return {"careers": [_serialize_career(c, saved_ids, include_details=True) for c in careers]}


@router.get("/{career_id}")
def get_career_detail(
    career_id: int,
    current_user: Optional[User] = Depends(get_optional_user),
    db: Session = Depends(get_db),
):
    career = (
        db.query(Career)
        .options(
            joinedload(Career.career_skills).joinedload(CareerSkill.skill),
            joinedload(Career.career_courses).joinedload(CareerCourse.course),
        )
        .filter_by(id=career_id)
        .first()
    )
    if not career:
        raise HTTPException(status_code=404, detail="Career not found")

    saved_ids = set()
    if current_user:
        saved_ids = {s.career_id for s in db.query(SavedCareer.career_id).filter_by(user_id=current_user.id).all()}
        # Record recently viewed
        rv = db.query(RecentlyViewedCareer).filter_by(user_id=current_user.id, career_id=career.id).first()
        if rv:
            rv.viewed_at = datetime.utcnow()
        else:
            db.add(RecentlyViewedCareer(user_id=current_user.id, career_id=career.id, viewed_at=datetime.utcnow()))
        db.commit()

    return _serialize_career(career, saved_ids, include_details=True)
