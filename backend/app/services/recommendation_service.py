from datetime import datetime
from typing import Dict, Any, List
from sqlalchemy.orm import Session, joinedload

from app.models.models import (
    User, StudentProfile, StudentSkill, StudentInterest,
    Career, CareerSkill, CareerCourse, Recommendation, Course
)
from app.ml.recommender import generate_career_recommendations, compute_skill_gap_for_career


def calculate_profile_completion(profile: StudentProfile, skills_count: int, interests_count: int) -> int:
    checks = [
        bool(profile.age),
        bool(profile.location),
        bool(profile.education_level),
        bool(profile.degree),
        bool(profile.department),
        bool(profile.college_name),
        profile.cgpa is not None,
        bool(profile.favourite_subjects),
        bool(profile.programming_languages),
        bool(profile.preferred_job_role),
        profile.expected_salary is not None,
        bool(profile.preferred_work_environment),
        bool(profile.career_goals),
        skills_count >= 2,
        interests_count >= 1,
    ]
    return int(round((sum(checks) / len(checks)) * 100))


def build_student_ml_payload(db: Session, user: User) -> Dict[str, Any]:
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
        "name": user.full_name,
        "degree": profile.degree or "",
        "department": profile.department or "",
        "education_level": profile.education_level or "",
        "cgpa": float(profile.cgpa) if profile.cgpa is not None else None,
        "cgpa_scale": profile.cgpa_scale or "10.0",
        "favourite_subjects": profile.favourite_subjects or "",
        "programming_languages": profile.programming_languages or "",
        "communication_level": profile.communication_level,
        "leadership_level": profile.leadership_level,
        "problem_solving_level": profile.problem_solving_level,
        "analytical_level": profile.analytical_level,
        "preferred_job_role": profile.preferred_job_role or "",
        "expected_salary": profile.expected_salary or 0,
        "preferred_work_environment": profile.preferred_work_environment or "",
        "career_goals": profile.career_goals or "",
        "assessment_summary": profile.assessment_summary or {},
        "skills": {ss.skill.name: ss.proficiency for ss in s_skills if ss.skill},
        "interests": {si.interest.name: si.intensity for si in s_interests if si.interest},
    }


def load_careers_ml_payload(db: Session) -> List[Dict[str, Any]]:
    careers = (
        db.query(Career)
        .options(joinedload(Career.career_skills).joinedload(CareerSkill.skill))
        .all()
    )
    payload = []
    for c in careers:
        payload.append({
            "id": c.id,
            "title": c.title,
            "category": c.category,
            "short_description": c.short_description,
            "preferred_degrees": c.preferred_degrees or [],
            "salary_min": c.salary_min,
            "salary_max": c.salary_max,
            "interest_tags": c.interest_tags or [],
            "trait_profile": c.trait_profile or {},
            "work_environments": c.work_environments or [],
            "skills": [
                {
                    "name": cs.skill.name,
                    "category": cs.skill.category,
                    "importance": float(cs.importance),
                    "required_level": cs.required_level,
                    "is_core": cs.is_core,
                }
                for cs in c.career_skills
                if cs.skill
            ],
        })
    return payload


def run_and_store_recommendations(db: Session, user_id: int, top_k: int = 5) -> List[Dict[str, Any]]:
    user = db.query(User).filter_by(id=user_id).first()
    if not user:
        return []

    student_data = build_student_ml_payload(db, user)
    careers_data = load_careers_ml_payload(db)

    results = generate_career_recommendations(student_data, careers_data, top_k=top_k)

    # Clear old recommendations for this user and store fresh top-k
    db.query(Recommendation).filter_by(user_id=user_id).delete()
    now = datetime.utcnow()
    for item in results:
        db.add(Recommendation(
            user_id=user_id,
            career_id=item["career_id"],
            rank_position=item["rank_position"],
            match_score=item["match_score"],
            skills_score=item["skills_score"],
            interests_score=item["interests_score"],
            education_score=item["education_score"],
            assessment_score=item["assessment_score"],
            preferences_score=item["preferences_score"],
            matched_skills=item["matched_skills"],
            missing_skills=item["missing_skills"],
            explanation=item["explanation"],
            generated_at=now,
        ))
    db.commit()

    return get_enriched_recommendations(db, user_id)


def get_enriched_recommendations(db: Session, user_id: int) -> List[Dict[str, Any]]:
    recs = (
        db.query(Recommendation)
        .options(
            joinedload(Recommendation.career)
            .joinedload(Career.career_skills)
            .joinedload(CareerSkill.skill),
            joinedload(Recommendation.career)
            .joinedload(Career.career_courses)
            .joinedload(CareerCourse.course),
        )
        .filter_by(user_id=user_id)
        .order_by(Recommendation.rank_position.asc())
        .all()
    )

    output = []
    for r in recs:
        c = r.career
        if not c:
            continue
        courses = [
            {
                "id": cc.course.id,
                "title": cc.course.title,
                "platform": cc.course.platform,
                "difficulty": cc.course.difficulty,
                "duration": cc.course.duration,
                "url": cc.course.url,
                "is_free": cc.course.is_free,
                "rating": float(cc.course.rating),
            }
            for cc in c.career_courses[:4]
            if cc.course
        ]
        output.append({
            "id": r.id,
            "career_id": c.id,
            "slug": c.slug,
            "title": c.title,
            "category": c.category,
            "short_description": c.short_description,
            "description": c.description,
            "education_requirements": c.education_requirements,
            "salary_min": c.salary_min,
            "salary_max": c.salary_max,
            "salary_currency": c.salary_currency,
            "growth_outlook": c.growth_outlook,
            "growth_description": c.growth_description,
            "rank_position": r.rank_position,
            "match_score": float(r.match_score),
            "breakdown": {
                "skills": float(r.skills_score),
                "interests": float(r.interests_score),
                "education": float(r.education_score),
                "assessment": float(r.assessment_score),
                "preferences": float(r.preferences_score),
            },
            "required_skills": [
                {
                    "name": cs.skill.name,
                    "required_level": cs.required_level,
                    "importance": float(cs.importance),
                    "is_core": cs.is_core,
                }
                for cs in c.career_skills
                if cs.skill
            ],
            "matched_skills": r.matched_skills or [],
            "missing_skills": r.missing_skills or [],
            "explanation": r.explanation,
            "recommended_courses": courses,
            "generated_at": r.generated_at.isoformat() if r.generated_at else None,
        })
    return output


def get_skill_gap_report(db: Session, user: User, career_id: int) -> Dict[str, Any]:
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
        return {}

    payload = build_student_ml_payload(db, user)
    raw_langs = payload.get("programming_languages") or ""
    prog_langs = [x.strip() for x in raw_langs.replace(";", ",").split(",") if x.strip()]

    career_skills = [
        {
            "name": cs.skill.name,
            "category": cs.skill.category,
            "importance": float(cs.importance),
            "required_level": cs.required_level,
            "is_core": cs.is_core,
        }
        for cs in career.career_skills
        if cs.skill
    ]

    gap = compute_skill_gap_for_career(payload["skills"], prog_langs, career_skills)
    missing_names = {m["skill"].lower() for m in gap["missing_skills"]}
    improve_names = {m["skill"].lower() for m in gap["skills_to_improve"]}

    # Match relevant courses targeting missing/improve skills
    target_skills = missing_names | improve_names
    recommended_courses = []
    seen_ids = set()

    for cc in career.career_courses:
        course = cc.course
        if not course or course.id in seen_ids:
            continue
        tags = {t.lower() for t in (course.skill_tags or [])}
        overlap = tags & target_skills
        recommended_courses.append({
            "id": course.id,
            "title": course.title,
            "platform": course.platform,
            "description": course.description,
            "difficulty": course.difficulty,
            "duration": course.duration,
            "url": course.url,
            "is_free": course.is_free,
            "rating": float(course.rating),
            "covers_missing": list(overlap),
        })
        seen_ids.add(course.id)

    # Also grab any global course that directly covers missing skills
    if target_skills:
        for course in db.query(Course).all():
            if course.id in seen_ids:
                continue
            tags = {t.lower() for t in (course.skill_tags or [])}
            overlap = tags & target_skills
            if overlap:
                recommended_courses.append({
                    "id": course.id,
                    "title": course.title,
                    "platform": course.platform,
                    "description": course.description,
                    "difficulty": course.difficulty,
                    "duration": course.duration,
                    "url": course.url,
                    "is_free": course.is_free,
                    "rating": float(course.rating),
                    "covers_missing": list(overlap),
                })
                seen_ids.add(course.id)

    recommended_courses.sort(key=lambda x: len(x["covers_missing"]), reverse=True)

    return {
        "career_id": career.id,
        "career_title": career.title,
        "category": career.category,
        **gap,
        "recommended_courses": recommended_courses[:6],
    }
