from typing import List, Optional, Dict, Any
from pydantic import BaseModel, EmailStr, Field


# -------------------- Auth Schemas --------------------
class RegisterRequest(BaseModel):
    full_name: str = Field(..., min_length=2, max_length=120)
    email: EmailStr
    password: str = Field(..., min_length=6, max_length=128)


class LoginRequest(BaseModel):
    email: EmailStr
    password: str = Field(..., min_length=1)


class ForgotPasswordRequest(BaseModel):
    email: EmailStr


class ResetPasswordRequest(BaseModel):
    token: str = Field(..., min_length=6)
    new_password: str = Field(..., min_length=6, max_length=128)


class ChangePasswordRequest(BaseModel):
    current_password: str
    new_password: str = Field(..., min_length=6, max_length=128)


class UserResponse(BaseModel):
    id: int
    full_name: str
    email: str
    role: str
    is_active: bool

    class Config:
        from_attributes = True


class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
    user: UserResponse


# -------------------- Profile Schemas --------------------
class SkillInput(BaseModel):
    skill_id: int
    proficiency: int = Field(default=3, ge=1, le=5)


class InterestInput(BaseModel):
    interest_id: int
    intensity: int = Field(default=4, ge=1, le=5)


class ProfileUpdateRequest(BaseModel):
    full_name: Optional[str] = Field(None, min_length=2, max_length=120)
    age: Optional[int] = Field(None, ge=14, le=80)
    location: Optional[str] = Field(None, max_length=150)
    education_level: Optional[str] = Field(None, max_length=100)
    degree: Optional[str] = Field(None, max_length=120)
    department: Optional[str] = Field(None, max_length=120)
    college_name: Optional[str] = Field(None, max_length=200)
    cgpa: Optional[float] = Field(None, ge=0, le=100)
    cgpa_scale: Optional[str] = Field(None, max_length=20)
    favourite_subjects: Optional[str] = None
    programming_languages: Optional[str] = None
    communication_level: Optional[int] = Field(None, ge=1, le=5)
    leadership_level: Optional[int] = Field(None, ge=1, le=5)
    problem_solving_level: Optional[int] = Field(None, ge=1, le=5)
    analytical_level: Optional[int] = Field(None, ge=1, le=5)
    preferred_job_role: Optional[str] = Field(None, max_length=150)
    expected_salary: Optional[int] = Field(None, ge=0, le=1000000)
    preferred_work_environment: Optional[str] = Field(None, max_length=100)
    career_goals: Optional[str] = None
    skills: Optional[List[SkillInput]] = None
    interests: Optional[List[InterestInput]] = None


# -------------------- Assessment Schemas --------------------
class AnswerItem(BaseModel):
    question_id: int
    selected_option: str = Field(..., min_length=1, max_length=10)


class AssessmentSubmitRequest(BaseModel):
    answers: List[AnswerItem] = Field(..., min_length=1)


# -------------------- Roadmap Schemas --------------------
class RoadmapProgressUpdate(BaseModel):
    roadmap_id: int
    completed: bool
    notes: Optional[str] = Field(None, max_length=500)


# -------------------- Chatbot Schemas --------------------
class ChatMessageRequest(BaseModel):
    message: str = Field(..., min_length=1, max_length=2000)


# -------------------- Admin Schemas --------------------
class AdminUserUpdate(BaseModel):
    role: Optional[str] = None
    is_active: Optional[bool] = None
    full_name: Optional[str] = None


class AdminCareerCreate(BaseModel):
    title: str = Field(..., min_length=2, max_length=120)
    category: str = Field(..., min_length=2, max_length=80)
    short_description: str = Field(..., min_length=10, max_length=300)
    description: str = Field(..., min_length=20)
    education_requirements: str
    salary_min: int = Field(..., ge=0)
    salary_max: int = Field(..., ge=0)
    growth_outlook: str = "High Growth"
    growth_description: str = "Strong industry demand expected over the next decade."
    responsibilities: List[str] = Field(default_factory=list)
    interest_tags: List[str] = Field(default_factory=list)
    preferred_degrees: List[str] = Field(default_factory=list)
    work_environments: List[str] = Field(default_factory=lambda: ["Remote", "Hybrid", "On-site"])
    trait_profile: Dict[str, float] = Field(default_factory=dict)
    demand_score: int = Field(default=85, ge=0, le=100)


class AdminCourseCreate(BaseModel):
    title: str = Field(..., min_length=2, max_length=200)
    platform: str = Field(..., min_length=2, max_length=100)
    description: str = Field(..., min_length=10)
    difficulty: str = "Beginner"
    duration: str = "6 weeks"
    url: str = Field(..., min_length=8, max_length=500)
    skill_tags: List[str] = Field(default_factory=list)
    is_free: bool = False
    rating: float = Field(default=4.7, ge=0, le=5)
    career_ids: List[int] = Field(default_factory=list)


class AdminQuestionCreate(BaseModel):
    question_text: str = Field(..., min_length=5)
    dimension: str = Field(..., min_length=2, max_length=60)
    options_json: List[Dict[str, Any]]
    display_order: int = 0
    is_active: bool = True
