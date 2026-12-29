from datetime import datetime
from sqlalchemy import (
    Column, Integer, String, Text, Boolean, DateTime, Numeric, ForeignKey,
    JSON, UniqueConstraint, Index
)
from sqlalchemy.orm import relationship
from app.database.connection import Base


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    full_name = Column(String(120), nullable=False)
    email = Column(String(191), nullable=False, unique=True, index=True)
    password_hash = Column(String(255), nullable=False)
    role = Column(String(20), nullable=False, default="student", index=True)  # student | admin
    is_active = Column(Boolean, nullable=False, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    profile = relationship("StudentProfile", back_populates="user", uselist=False, cascade="all, delete-orphan")
    skills = relationship("StudentSkill", back_populates="user", cascade="all, delete-orphan")
    interests = relationship("StudentInterest", back_populates="user", cascade="all, delete-orphan")
    answers = relationship("AssessmentAnswer", back_populates="user", cascade="all, delete-orphan")
    recommendations = relationship("Recommendation", back_populates="user", cascade="all, delete-orphan")
    roadmap_progress = relationship("RoadmapProgress", back_populates="user", cascade="all, delete-orphan")
    saved_careers = relationship("SavedCareer", back_populates="user", cascade="all, delete-orphan")
    chat_messages = relationship("ChatHistory", back_populates="user", cascade="all, delete-orphan")


class PasswordResetToken(Base):
    __tablename__ = "password_reset_tokens"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
    token = Column(String(255), nullable=False, unique=True, index=True)
    expires_at = Column(DateTime, nullable=False)
    used = Column(Boolean, nullable=False, default=False)
    created_at = Column(DateTime, default=datetime.utcnow)


class StudentProfile(Base):
    __tablename__ = "student_profiles"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), nullable=False, unique=True)
    age = Column(Integer, nullable=True)
    location = Column(String(150), nullable=True)
    education_level = Column(String(100), nullable=True)
    degree = Column(String(120), nullable=True)
    department = Column(String(120), nullable=True)
    college_name = Column(String(200), nullable=True)
    cgpa = Column(Numeric(5, 2), nullable=True)
    cgpa_scale = Column(String(20), nullable=False, default="10.0")
    favourite_subjects = Column(Text, nullable=True)
    programming_languages = Column(Text, nullable=True)
    communication_level = Column(Integer, nullable=False, default=3)
    leadership_level = Column(Integer, nullable=False, default=3)
    problem_solving_level = Column(Integer, nullable=False, default=3)
    analytical_level = Column(Integer, nullable=False, default=3)
    preferred_job_role = Column(String(150), nullable=True)
    expected_salary = Column(Integer, nullable=True)
    preferred_work_environment = Column(String(100), nullable=True)
    career_goals = Column(Text, nullable=True)
    assessment_completed = Column(Boolean, nullable=False, default=False)
    assessment_summary = Column(JSON, nullable=True)
    profile_completion = Column(Integer, nullable=False, default=0)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    user = relationship("User", back_populates="profile")


class Skill(Base):
    __tablename__ = "skills"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False, unique=True)
    category = Column(String(40), nullable=False, default="technical", index=True)


class StudentSkill(Base):
    __tablename__ = "student_skills"
    __table_args__ = (UniqueConstraint("user_id", "skill_id", name="uq_user_skill"),)

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
    skill_id = Column(Integer, ForeignKey("skills.id", ondelete="CASCADE"), nullable=False)
    proficiency = Column(Integer, nullable=False, default=3)  # 1-5
    created_at = Column(DateTime, default=datetime.utcnow)

    user = relationship("User", back_populates="skills")
    skill = relationship("Skill")


class Interest(Base):
    __tablename__ = "interests"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False, unique=True)
    description = Column(String(255), nullable=True)


class StudentInterest(Base):
    __tablename__ = "student_interests"
    __table_args__ = (UniqueConstraint("user_id", "interest_id", name="uq_user_interest"),)

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
    interest_id = Column(Integer, ForeignKey("interests.id", ondelete="CASCADE"), nullable=False)
    intensity = Column(Integer, nullable=False, default=4)

    user = relationship("User", back_populates="interests")
    interest = relationship("Interest")


class AssessmentQuestion(Base):
    __tablename__ = "assessment_questions"

    id = Column(Integer, primary_key=True, index=True)
    question_text = Column(Text, nullable=False)
    dimension = Column(String(60), nullable=False, index=True)
    options_json = Column(JSON, nullable=False)
    display_order = Column(Integer, nullable=False, default=0, index=True)
    is_active = Column(Boolean, nullable=False, default=True)


class AssessmentAnswer(Base):
    __tablename__ = "assessment_answers"
    __table_args__ = (UniqueConstraint("user_id", "question_id", name="uq_user_question"),)

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
    question_id = Column(Integer, ForeignKey("assessment_questions.id", ondelete="CASCADE"), nullable=False)
    selected_option = Column(String(10), nullable=False)
    score_value = Column(Numeric(5, 2), nullable=False, default=0)
    submitted_at = Column(DateTime, default=datetime.utcnow)

    user = relationship("User", back_populates="answers")
    question = relationship("AssessmentQuestion")


class Career(Base):
    __tablename__ = "careers"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(120), nullable=False, unique=True)
    slug = Column(String(140), nullable=False, unique=True)
    category = Column(String(80), nullable=False, index=True)
    short_description = Column(String(300), nullable=False)
    description = Column(Text, nullable=False)
    education_requirements = Column(String(255), nullable=False)
    preferred_degrees = Column(JSON, nullable=True)
    salary_min = Column(Integer, nullable=False)
    salary_max = Column(Integer, nullable=False)
    salary_currency = Column(String(10), nullable=False, default="USD")
    growth_outlook = Column(String(60), nullable=False)
    growth_description = Column(Text, nullable=False)
    responsibilities = Column(JSON, nullable=False)
    interest_tags = Column(JSON, nullable=False)
    trait_profile = Column(JSON, nullable=False)
    work_environments = Column(JSON, nullable=False)
    demand_score = Column(Integer, nullable=False, default=85)
    created_at = Column(DateTime, default=datetime.utcnow)

    career_skills = relationship("CareerSkill", back_populates="career", cascade="all, delete-orphan")
    career_courses = relationship("CareerCourse", back_populates="career", cascade="all, delete-orphan")
    roadmap_steps = relationship("Roadmap", back_populates="career", cascade="all, delete-orphan", order_by="Roadmap.step_number")


class CareerSkill(Base):
    __tablename__ = "career_skills"
    __table_args__ = (UniqueConstraint("career_id", "skill_id", name="uq_career_skill"),)

    id = Column(Integer, primary_key=True, index=True)
    career_id = Column(Integer, ForeignKey("careers.id", ondelete="CASCADE"), nullable=False)
    skill_id = Column(Integer, ForeignKey("skills.id", ondelete="CASCADE"), nullable=False)
    importance = Column(Numeric(3, 2), nullable=False, default=0.80)
    required_level = Column(Integer, nullable=False, default=3)
    is_core = Column(Boolean, nullable=False, default=True)

    career = relationship("Career", back_populates="career_skills")
    skill = relationship("Skill")


class Recommendation(Base):
    __tablename__ = "recommendations"
    __table_args__ = (Index("idx_rec_user", "user_id"),)

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
    career_id = Column(Integer, ForeignKey("careers.id", ondelete="CASCADE"), nullable=False)
    rank_position = Column(Integer, nullable=False)
    match_score = Column(Numeric(5, 2), nullable=False)
    skills_score = Column(Numeric(5, 2), nullable=False)
    interests_score = Column(Numeric(5, 2), nullable=False)
    education_score = Column(Numeric(5, 2), nullable=False)
    assessment_score = Column(Numeric(5, 2), nullable=False)
    preferences_score = Column(Numeric(5, 2), nullable=False)
    matched_skills = Column(JSON, nullable=True)
    missing_skills = Column(JSON, nullable=True)
    explanation = Column(Text, nullable=True)
    generated_at = Column(DateTime, default=datetime.utcnow)

    user = relationship("User", back_populates="recommendations")
    career = relationship("Career")


class Course(Base):
    __tablename__ = "courses"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(200), nullable=False)
    platform = Column(String(100), nullable=False)
    description = Column(Text, nullable=False)
    difficulty = Column(String(30), nullable=False, default="Beginner")
    duration = Column(String(60), nullable=False)
    url = Column(String(500), nullable=False)
    skill_tags = Column(JSON, nullable=True)
    is_free = Column(Boolean, nullable=False, default=False)
    rating = Column(Numeric(3, 2), nullable=False, default=4.70)
    created_at = Column(DateTime, default=datetime.utcnow)


class CareerCourse(Base):
    __tablename__ = "career_courses"
    __table_args__ = (UniqueConstraint("career_id", "course_id", name="uq_career_course"),)

    id = Column(Integer, primary_key=True, index=True)
    career_id = Column(Integer, ForeignKey("careers.id", ondelete="CASCADE"), nullable=False)
    course_id = Column(Integer, ForeignKey("courses.id", ondelete="CASCADE"), nullable=False)

    career = relationship("Career", back_populates="career_courses")
    course = relationship("Course")


class Roadmap(Base):
    __tablename__ = "roadmaps"
    __table_args__ = (UniqueConstraint("career_id", "step_number", name="uq_career_step"),)

    id = Column(Integer, primary_key=True, index=True)
    career_id = Column(Integer, ForeignKey("careers.id", ondelete="CASCADE"), nullable=False)
    step_number = Column(Integer, nullable=False)
    title = Column(String(180), nullable=False)
    description = Column(Text, nullable=False)
    estimated_duration = Column(String(60), nullable=False)
    resources_json = Column(JSON, nullable=True)
    phase = Column(String(60), nullable=False, default="Foundation")

    career = relationship("Career", back_populates="roadmap_steps")


class RoadmapProgress(Base):
    __tablename__ = "roadmap_progress"
    __table_args__ = (UniqueConstraint("user_id", "roadmap_id", name="uq_user_roadmap"),)

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
    roadmap_id = Column(Integer, ForeignKey("roadmaps.id", ondelete="CASCADE"), nullable=False)
    completed = Column(Boolean, nullable=False, default=False)
    completed_at = Column(DateTime, nullable=True)
    notes = Column(String(500), nullable=True)

    user = relationship("User", back_populates="roadmap_progress")
    roadmap = relationship("Roadmap")


class SavedCareer(Base):
    __tablename__ = "saved_careers"
    __table_args__ = (UniqueConstraint("user_id", "career_id", name="uq_user_saved_career"),)

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
    career_id = Column(Integer, ForeignKey("careers.id", ondelete="CASCADE"), nullable=False)
    saved_at = Column(DateTime, default=datetime.utcnow)

    user = relationship("User", back_populates="saved_careers")
    career = relationship("Career")


class RecentlyViewedCareer(Base):
    __tablename__ = "recently_viewed_careers"
    __table_args__ = (UniqueConstraint("user_id", "career_id", name="uq_user_viewed_career"),)

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
    career_id = Column(Integer, ForeignKey("careers.id", ondelete="CASCADE"), nullable=False)
    viewed_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    career = relationship("Career")


class ChatHistory(Base):
    __tablename__ = "chat_history"
    __table_args__ = (Index("idx_chat_user", "user_id"),)

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
    role = Column(String(20), nullable=False)  # user | assistant
    message = Column(Text, nullable=False)
    provider = Column(String(50), nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)

    user = relationship("User", back_populates="chat_messages")
