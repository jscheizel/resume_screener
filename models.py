"""
Pydantic models for structured data extraction and state management.
"""

from typing import List, Optional, TypedDict
from pydantic import BaseModel, Field, field_validator


# ============== Extraction Models ==============

def _str_to_list(v):
    """Helper function to convert comma-separated strings to lists."""
    if isinstance(v, str):
        return [item.strip() for item in v.split(',') if item.strip()]
    return v


class JobRequirements(BaseModel):
    """Structured extraction of job description requirements."""
    hard_skills: List[str] = Field(default_factory=list, description="Technical skills required")
    soft_skills: List[str] = Field(default_factory=list, description="Soft skills required")
    min_experience_years: int = Field(default=0, description="Minimum years of experience")
    education_requirements: List[str] = Field(default_factory=list, description="Required education/certifications")
    responsibilities: List[str] = Field(default_factory=list, description="Key job responsibilities")
    
    @field_validator('hard_skills', 'soft_skills', 'education_requirements', 'responsibilities', mode='before')
    @classmethod
    def convert_to_list(cls, v):
        return _str_to_list(v)


class CandidateProfile(BaseModel):
    """Structured extraction of candidate resume."""
    hard_skills: List[str] = Field(default_factory=list, description="Technical skills possessed")
    soft_skills: List[str] = Field(default_factory=list, description="Soft skills demonstrated")
    total_experience_years: int = Field(default=0, description="Total years of experience")
    education: List[str] = Field(default_factory=list, description="Education and certifications")
    work_history: List[str] = Field(default_factory=list, description="Previous job roles and companies")
    achievements: List[str] = Field(default_factory=list, description="Notable achievements")
    
    @field_validator('hard_skills', 'soft_skills', 'education', 'work_history', 'achievements', mode='before')
    @classmethod
    def convert_to_list(cls, v):
        return _str_to_list(v)


class SkillMatch(BaseModel):
    """Result of skill matching analysis."""
    matched_hard_skills: List[str] = Field(default_factory=list)
    missing_hard_skills: List[str] = Field(default_factory=list)
    matched_soft_skills: List[str] = Field(default_factory=list)
    missing_soft_skills: List[str] = Field(default_factory=list)
    hard_skills_score: float = Field(default=0.0, description="Score 0-100")
    soft_skills_score: float = Field(default=0.0, description="Score 0-100")
    experience_match: bool = Field(default=False)
    experience_score: float = Field(default=0.0, description="Score 0-100")
    education_score: float = Field(default=0.0, description="Score 0-100")
    
    @field_validator('matched_hard_skills', 'missing_hard_skills', 'matched_soft_skills', 'missing_soft_skills', mode='before')
    @classmethod
    def convert_to_list(cls, v):
        return _str_to_list(v)


class BiasCheckResult(BaseModel):
    """Result of bias check analysis."""
    bias_detected: bool = Field(default=False)
    bias_concerns: List[str] = Field(default_factory=list)
    recommendations: List[str] = Field(default_factory=list)
    fairness_score: float = Field(default=100.0, description="Score 0-100, higher is better")
    
    @field_validator('bias_concerns', 'recommendations', mode='before')
    @classmethod
    def convert_to_list(cls, v):
        return _str_to_list(v)


class QualityCheckResult(BaseModel):
    """Result of resume quality check."""
    resume_quality_score: float = Field(default=0.0, description="Score 0-100")
    issues_found: List[str] = Field(default_factory=list)
    strengths: List[str] = Field(default_factory=list)
    improvement_suggestions: List[str] = Field(default_factory=list)
    
    @field_validator('issues_found', 'strengths', 'improvement_suggestions', mode='before')
    @classmethod
    def convert_to_list(cls, v):
        return _str_to_list(v)


class FinalDecision(BaseModel):
    """Final screening decision."""
    final_score: float = Field(description="Overall score 0-100")
    decision: str = Field(description="Shortlisted, On Hold, or Rejected")
    summary: str = Field(description="Brief summary of the decision")
    key_strengths: List[str] = Field(default_factory=list)
    key_concerns: List[str] = Field(default_factory=list)
    interview_recommendations: List[str] = Field(default_factory=list)
    
    @field_validator('key_strengths', 'key_concerns', 'interview_recommendations', mode='before')
    @classmethod
    def convert_to_list(cls, v):
        return _str_to_list(v)


# ============== Graph State ==============

class GraphState(TypedDict):
    """State object passed through the LangGraph nodes."""
    job_description: str
    resume: str
    job_requirements: Optional[dict]
    candidate_profile: Optional[dict]
    skill_match: Optional[dict]
    bias_check: Optional[dict]
    quality_check: Optional[dict]
    final_decision: Optional[dict]
    current_step: str
    error: Optional[str]
