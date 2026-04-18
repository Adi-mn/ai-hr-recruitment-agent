from datetime import date
from typing import List, Optional

from pydantic import BaseModel, Field, EmailStr


class CandidateCreate(BaseModel):
    first_name: str = Field(..., example="Alice")
    last_name: str = Field(..., example="Chen")
    email: EmailStr = Field(..., example="alice@example.com")
    skills: List[str] = Field(default_factory=list, example=["python", "data analysis"])
    experience_years: int = Field(..., example=4)


class CandidateRead(CandidateCreate):
    id: int
    created_at: Optional[date]

    class Config:
        from_attributes = True


class JobCreate(BaseModel):
    title: str = Field(..., example="Technical Recruiter")
    department: str = Field(..., example="Human Resources")
    description: str = Field(..., example="Manage full-cycle recruiting for technical teams.")
    required_skills: List[str] = Field(default_factory=list, example=["communication", "sourcing"])
    min_experience_years: int = Field(..., example=2)


class JobRead(JobCreate):
    id: int
    created_at: Optional[date]

    class Config:
        from_attributes = True


class RecommendationRequest(BaseModel):
    candidate_id: int
    job_id: int


class RecommendationRead(BaseModel):
    candidate_id: int
    job_id: int
    score: float
    match_details: List[str]

    class Config:
        from_attributes = True
