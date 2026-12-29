from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session, joinedload

from app.database.connection import get_db
from app.models.models import (
    User, StudentProfile, Skill, StudentSkill, Interest, StudentInterest,
    SavedCareer, RecentlyViewedCareer, Career, Roadmap, RoadmapProgress,
    Course, CareerCourse
)
from app.schemas.schemas import ProfileUpdateRequest
from app.middleware.auth import get_current_user
from app.services.recommendation_service import (
    calculate_profile_completion, get_enriched_recommendations
)

router = APIRouter(prefix="/api/student", tags=["Student"])


def _serialize_profile(db: Session, user: User) -> dict:
    profile = db.query(StudentProfile).filter_by(user_id=user.id).first()
    if not profile:
        profile = StudentProfile(user_id=user.id)
        db.add(profile)
        db.commit()
        db.refresh(profile)

    s_skills = (
        db.query(StudentSkill)
        .options(joinedload(StudentSkill.skill))
        .filter_by(user_id=user.id)
        .all()
    )
    s_interests = (
        db.query(StudentInterest)
        .options(joinedload(StudentInterest.interest))
        .filter_by(user_id=user.id)
        .all()
    )

    return {
        "user_id": user.id,
        "full_name": user.full_name,
        "email": user.email,
        "role": user.role,
        "age": profile.age,
        "location": profile.location,
        "education_level": profile.education_level,
        "degree": profile.degree,
        "department": profile.department,
        "college_name": profile.college_name,
        "cgpa": float(profile.cgpa) if profile.cgpa is not None else None,
        "cgpa_scale": profile.cgpa_scale,
        "favourite_subjects": profile.favourite_subjects,
        "programming_languages": profile.programming_languages,
        "communication_level": profile.communication_level,
        "leadership_level": profile.leadership_level,
        "problem_solving_level": profile.problem_solving_level,
        "analytical_level": profile.analytical_level,
        "preferred_job_role": profile.preferred_job_role,
        "expected_salary": profile.expected_salary,
        "preferred_work_environment": profile.preferred_work_environment,
        "career_goals": profile.career_goals,
        "assessment_completed": profile.assessment_completed,
        "assessment_summary": profile.assessment_summary,
        "profile_completion": profile.profile_completion,
        "skills": [
            {
                "skill_id": ss.skill_id,
                "name": ss.skill.name,
                "category": ss.skill.category,
                "proficiency": ss.proficiency,
            }
            for ss in s_skills
            if ss.skill
        ],
        "interests": [
            {
                "interest_id": si.interest_id,
                "name": si.interest.name,
                "intensity": si.intensity,
            }
            for si in s_interests
            if si.interest
        ],
    }


@router.get("/profile")
def get_profile(current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    return _serialize_profile(db, current_user)


@router.put("/profile")
def update_profile(
    payload: ProfileUpdateRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    profile = db.query(StudentProfile).filter_by(user_id=current_user.id).first()
    if not profile:
        profile = StudentProfile(user_id=current_user.id)
        db.add(profile)
        db.flush()

    if payload.full_name is not None:
        current_user.full_name = payload.full_name.strip()

    scalar_fields = [
        "age", "location", "education_level", "degree", "department",
        "college_name", "cgpa", "cgpa_scale", "favourite_subjects",
        "programming_languages", "communication_level", "leadership_level",
        "problem_solving_level", "analytical_level", "preferred_job_role",
        "expected_salary", "preferred_work_environment", "career_goals",
    ]
    for field in scalar_fields:
        val = getattr(payload, field)
        if val is not None:
            setattr(profile, field, val)

    if payload.skills is not None:
        db.query(StudentSkill).filter_by(user_id=current_user.id).delete()
        valid_ids = {s.id for s in db.query(Skill.id).all()}
        seen = set()
        for sk in payload.skills:
            if sk.skill_id in valid_ids and sk.skill_id not in seen:
                db.add(StudentSkill(
                    user_id=current_user.id,
                    skill_id=sk.skill_id,
                    proficiency=sk.proficiency,
                ))
                seen.add(sk.skill_id)

    if payload.interests is not None:
        db.query(StudentInterest).filter_by(user_id=current_user.id).delete()
        valid_ids = {i.id for i in db.query(Interest.id).all()}
        seen = set()
        for it in payload.interests:
            if it.interest_id in valid_ids and it.interest_id not in seen:
                db.add(StudentInterest(
                    user_id=current_user.id,
                    interest_id=it.interest_id,
                    intensity=it.intensity,
                ))
                seen.add(it.interest_id)

    db.flush()
    skills_count = db.query(StudentSkill).filter_by(user_id=current_user.id).count()
    interests_count = db.query(StudentInterest).filter_by(user_id=current_user.id).count()
    profile.profile_completion = calculate_profile_completion(profile, skills_count, interests_count)

    db.commit()
    return _serialize_profile(db, current_user)


@router.get("/catalogs")
def get_catalogs(db: Session = Depends(get_db)):
    skills = db.query(Skill).order_by(Skill.category, Skill.name).all()
    interests = db.query(Interest).order_by(Interest.name).all()
    return {
        "skills": [{"id": s.id, "name": s.name, "category": s.category} for s in skills],
        "interests": [{"id": i.id, "name": i.name, "description": i.description} for i in interests],
    }


@router.get("/dashboard")
def get_dashboard(current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    profile_data = _serialize_profile(db, current_user)
    recommendations = get_enriched_recommendations(db, current_user.id)

    # Recently viewed careers
    recent = (
        db.query(RecentlyViewedCareer)
        .options(joinedload(RecentlyViewedCareer.career))
        .filter_by(user_id=current_user.id)
        .order_by(RecentlyViewedCareer.viewed_at.desc())
        .limit(4)
        .all()
    )
    recently_viewed = [
        {
            "id": rv.career.id,
            "title": rv.career.title,
            "category": rv.career.category,
            "salary_min": rv.career.salary_min,
            "salary_max": rv.career.salary_max,
            "growth_outlook": rv.career.growth_outlook,
            "viewed_at": rv.viewed_at.isoformat() if rv.viewed_at else None,
        }
        for rv in recent
        if rv.career
    ]

    # Saved careers count
    saved_count = db.query(SavedCareer).filter_by(user_id=current_user.id).count()

    # Roadmap progress summary (for top recommended career or overall completed steps)
    completed_steps = db.query(RoadmapProgress).filter_by(user_id=current_user.id, completed=True).count()
    top_career_progress = None
    if recommendations:
        top_cid = recommendations[0]["career_id"]
        total_top = db.query(Roadmap).filter_by(career_id=top_cid).count()
        step_ids = [r.id for r in db.query(Roadmap.id).filter_by(career_id=top_cid).all()]
        done_top = (
            db.query(RoadmapProgress)
            .filter(
                RoadmapProgress.user_id == current_user.id,
                RoadmapProgress.roadmap_id.in_(step_ids),
                RoadmapProgress.completed == True,
            )
            .count()
            if step_ids
            else 0
        )
        top_career_progress = {
            "career_id": top_cid,
            "career_title": recommendations[0]["title"],
            "completed_steps": done_top,
            "total_steps": total_top,
            "percentage": round((done_top / total_top) * 100) if total_top else 0,
        }

    # Recommended courses
    rec_courses = []
    seen_c = set()
    if recommendations:
        for r in recommendations[:3]:
            for c in r.get("recommended_courses", []):
                if c["id"] not in seen_c:
                    rec_courses.append({**c, "for_career": r["title"]})
                    seen_c.add(c["id"])
    else:
        for c in db.query(Course).limit(4).all():
            rec_courses.append({
                "id": c.id,
                "title": c.title,
                "platform": c.platform,
                "difficulty": c.difficulty,
                "duration": c.duration,
                "url": c.url,
                "is_free": c.is_free,
                "rating": float(c.rating),
                "for_career": "General Foundation",
            })

    # Skills chart data
    skills_chart = [
        {"name": s["name"][:14], "full_name": s["name"], "level": s["proficiency"], "max": 5}
        for s in profile_data["skills"][:8]
    ]

    # Interest chart data
    interests_chart = [
        {"name": i["name"], "value": i["intensity"]}
        for i in profile_data["interests"]
    ]

    return {
        "user": {
            "id": current_user.id,
            "full_name": current_user.full_name,
            "email": current_user.email,
            "role": current_user.role,
        },
        "profile_completion": profile_data["profile_completion"],
        "assessment_completed": profile_data["assessment_completed"],
        "assessment_summary": profile_data["assessment_summary"],
        "saved_careers_count": saved_count,
        "completed_roadmap_steps": completed_steps,
        "top_career_progress": top_career_progress,
        "recommendations": recommendations,
        "skills_chart": skills_chart,
        "interests_chart": interests_chart,
        "recommended_courses": rec_courses[:6],
        "recently_viewed": recently_viewed,
    }


@router.get("/saved-careers")
def get_saved_careers(current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    saved = (
        db.query(SavedCareer)
        .options(joinedload(SavedCareer.career))
        .filter_by(user_id=current_user.id)
        .order_by(SavedCareer.saved_at.desc())
        .all()
    )
    return [
        {
            "id": s.career.id,
            "slug": s.career.slug,
            "title": s.career.title,
            "category": s.career.category,
            "short_description": s.career.short_description,
            "salary_min": s.career.salary_min,
            "salary_max": s.career.salary_max,
            "growth_outlook": s.career.growth_outlook,
            "saved_at": s.saved_at.isoformat() if s.saved_at else None,
        }
        for s in saved
        if s.career
    ]


@router.post("/saved-careers/{career_id}")
def toggle_saved_career(
    career_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    career = db.query(Career).filter_by(id=career_id).first()
    if not career:
        raise HTTPException(status_code=404, detail="Career not found")

    existing = db.query(SavedCareer).filter_by(user_id=current_user.id, career_id=career_id).first()
    if existing:
        db.delete(existing)
        db.commit()
        return {"saved": False, "career_id": career_id, "message": "Removed from favourites"}
    db.add(SavedCareer(user_id=current_user.id, career_id=career_id))
    db.commit()
    return {"saved": True, "career_id": career_id, "message": "Saved to favourites"}
