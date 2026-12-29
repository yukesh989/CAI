import re
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import func

from app.database.connection import get_db
from app.models.models import (
    User, StudentProfile, Career, Course, CareerCourse,
    AssessmentQuestion, Recommendation, ChatHistory
)
from app.schemas.schemas import (
    AdminUserUpdate, AdminCareerCreate, AdminCourseCreate, AdminQuestionCreate
)
from app.middleware.auth import require_admin

router = APIRouter(prefix="/api/admin", tags=["Admin"])


def _slugify(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")


@router.get("/dashboard")
def admin_dashboard(
    admin: User = Depends(require_admin),
    db: Session = Depends(get_db),
):
    total_students = db.query(User).filter_by(role="student").count()
    total_admins = db.query(User).filter_by(role="admin").count()
    completed_assessments = db.query(StudentProfile).filter_by(assessment_completed=True).count()
    total_recommendations = db.query(Recommendation).count()
    total_careers = db.query(Career).count()
    total_courses = db.query(Course).count()
    total_questions = db.query(AssessmentQuestion).count()
    total_chats = db.query(ChatHistory).count()

    # Popular career categories from recommendations + career catalog
    cat_counts = (
        db.query(Career.category, func.count(Career.id))
        .group_by(Career.category)
        .all()
    )
    popular_categories = [{"name": cat, "count": cnt} for cat, cnt in cat_counts]

    # Top recommended careers across platform
    top_rec_rows = (
        db.query(Career.title, func.count(Recommendation.id).label("cnt"))
        .join(Recommendation, Recommendation.career_id == Career.id)
        .group_by(Career.id, Career.title)
        .order_by(func.count(Recommendation.id).desc())
        .limit(6)
        .all()
    )
    top_recommended = [{"title": t, "count": c} for t, c in top_rec_rows]

    recent_users = (
        db.query(User)
        .order_by(User.created_at.desc())
        .limit(5)
        .all()
    )

    return {
        "metrics": {
            "total_students": total_students,
            "total_admins": total_admins,
            "completed_assessments": completed_assessments,
            "generated_recommendations": total_recommendations,
            "total_careers": total_careers,
            "total_courses": total_courses,
            "total_questions": total_questions,
            "total_chats": total_chats,
        },
        "popular_categories": popular_categories,
        "top_recommended_careers": top_recommended,
        "recent_users": [
            {
                "id": u.id,
                "full_name": u.full_name,
                "email": u.email,
                "role": u.role,
                "is_active": u.is_active,
                "created_at": u.created_at.isoformat() if u.created_at else None,
            }
            for u in recent_users
        ],
    }


@router.get("/users")
def list_users(admin: User = Depends(require_admin), db: Session = Depends(get_db)):
    users = db.query(User).order_by(User.created_at.desc()).all()
    result = []
    for u in users:
        prof = db.query(StudentProfile).filter_by(user_id=u.id).first()
        rec_count = db.query(Recommendation).filter_by(user_id=u.id).count()
        result.append({
            "id": u.id,
            "full_name": u.full_name,
            "email": u.email,
            "role": u.role,
            "is_active": u.is_active,
            "profile_completion": prof.profile_completion if prof else 0,
            "assessment_completed": prof.assessment_completed if prof else False,
            "recommendations_count": rec_count,
            "created_at": u.created_at.isoformat() if u.created_at else None,
        })
    return {"users": result}


@router.put("/users/{user_id}")
def update_user(
    user_id: int,
    payload: AdminUserUpdate,
    admin: User = Depends(require_admin),
    db: Session = Depends(get_db),
):
    user = db.query(User).filter_by(id=user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    if payload.role in ("student", "admin"):
        user.role = payload.role
    if payload.is_active is not None:
        if user.id == admin.id and not payload.is_active:
            raise HTTPException(status_code=400, detail="Cannot deactivate your own admin account")
        user.is_active = payload.is_active
    if payload.full_name:
        user.full_name = payload.full_name.strip()
    db.commit()
    return {"message": "User updated", "id": user.id, "role": user.role, "is_active": user.is_active}


@router.delete("/users/{user_id}")
def delete_user(
    user_id: int,
    admin: User = Depends(require_admin),
    db: Session = Depends(get_db),
):
    if user_id == admin.id:
        raise HTTPException(status_code=400, detail="Cannot delete your own admin account")
    user = db.query(User).filter_by(id=user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    db.delete(user)
    db.commit()
    return {"message": "User deleted"}


# -------------------- Careers CRUD --------------------
@router.post("/careers", status_code=201)
def create_career(
    payload: AdminCareerCreate,
    admin: User = Depends(require_admin),
    db: Session = Depends(get_db),
):
    slug = _slugify(payload.title)
    if db.query(Career).filter((Career.title == payload.title) | (Career.slug == slug)).first():
        raise HTTPException(status_code=409, detail="Career with this title already exists")
    career = Career(
        title=payload.title.strip(),
        slug=slug,
        category=payload.category.strip(),
        short_description=payload.short_description.strip(),
        description=payload.description.strip(),
        education_requirements=payload.education_requirements.strip(),
        salary_min=payload.salary_min,
        salary_max=payload.salary_max,
        growth_outlook=payload.growth_outlook,
        growth_description=payload.growth_description,
        responsibilities=payload.responsibilities,
        interest_tags=payload.interest_tags,
        preferred_degrees=payload.preferred_degrees,
        work_environments=payload.work_environments,
        trait_profile=payload.trait_profile or {
            "logical_thinking": 0.7, "creativity": 0.6, "technical_interest": 0.7,
            "communication": 0.7, "leadership": 0.6, "problem_solving": 0.8,
            "analytical_skills": 0.7, "teamwork": 0.75,
        },
        demand_score=payload.demand_score,
    )
    db.add(career)
    db.commit()
    db.refresh(career)
    return {"message": "Career created", "id": career.id, "title": career.title}


@router.delete("/careers/{career_id}")
def delete_career(
    career_id: int,
    admin: User = Depends(require_admin),
    db: Session = Depends(get_db),
):
    career = db.query(Career).filter_by(id=career_id).first()
    if not career:
        raise HTTPException(status_code=404, detail="Career not found")
    db.delete(career)
    db.commit()
    return {"message": "Career deleted"}


# -------------------- Courses CRUD --------------------
@router.post("/courses", status_code=201)
def create_course(
    payload: AdminCourseCreate,
    admin: User = Depends(require_admin),
    db: Session = Depends(get_db),
):
    course = Course(
        title=payload.title.strip(),
        platform=payload.platform.strip(),
        description=payload.description.strip(),
        difficulty=payload.difficulty,
        duration=payload.duration,
        url=payload.url.strip(),
        skill_tags=payload.skill_tags,
        is_free=payload.is_free,
        rating=payload.rating,
    )
    db.add(course)
    db.flush()
    for cid in payload.career_ids:
        if db.query(Career).filter_by(id=cid).first():
            db.add(CareerCourse(career_id=cid, course_id=course.id))
    db.commit()
    db.refresh(course)
    return {"message": "Course created", "id": course.id, "title": course.title}


@router.delete("/courses/{course_id}")
def delete_course(
    course_id: int,
    admin: User = Depends(require_admin),
    db: Session = Depends(get_db),
):
    course = db.query(Course).filter_by(id=course_id).first()
    if not course:
        raise HTTPException(status_code=404, detail="Course not found")
    db.delete(course)
    db.commit()
    return {"message": "Course deleted"}


# -------------------- Assessment Questions CRUD --------------------
@router.get("/questions")
def list_questions(admin: User = Depends(require_admin), db: Session = Depends(get_db)):
    qs = db.query(AssessmentQuestion).order_by(AssessmentQuestion.display_order, AssessmentQuestion.id).all()
    return {
        "questions": [
            {
                "id": q.id,
                "question_text": q.question_text,
                "dimension": q.dimension,
                "options_json": q.options_json,
                "display_order": q.display_order,
                "is_active": q.is_active,
            }
            for q in qs
        ]
    }


@router.post("/questions", status_code=201)
def create_question(
    payload: AdminQuestionCreate,
    admin: User = Depends(require_admin),
    db: Session = Depends(get_db),
):
    q = AssessmentQuestion(
        question_text=payload.question_text.strip(),
        dimension=payload.dimension.strip(),
        options_json=payload.options_json,
        display_order=payload.display_order or (db.query(AssessmentQuestion).count() + 1),
        is_active=payload.is_active,
    )
    db.add(q)
    db.commit()
    db.refresh(q)
    return {"message": "Question created", "id": q.id}


@router.delete("/questions/{question_id}")
def delete_question(
    question_id: int,
    admin: User = Depends(require_admin),
    db: Session = Depends(get_db),
):
    q = db.query(AssessmentQuestion).filter_by(id=question_id).first()
    if not q:
        raise HTTPException(status_code=404, detail="Question not found")
    db.delete(q)
    db.commit()
    return {"message": "Question deleted"}
