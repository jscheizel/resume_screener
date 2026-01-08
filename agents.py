"""
Agent definitions for the Resume Screening multi-agent system.
Each agent is responsible for a specific task in the screening pipeline.
"""

from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage, SystemMessage
import json

from config import OPENAI_API_KEY, MODEL_NAME
from prompts import (
    JOB_EXTRACTION_PROMPT,
    RESUME_EXTRACTION_PROMPT,
    SKILL_MATCHING_PROMPT,
    BIAS_CHECK_PROMPT,
    QUALITY_CHECK_PROMPT,
    FINAL_DECISION_PROMPT
)
from models import (
    JobRequirements,
    CandidateProfile,
    SkillMatch,
    BiasCheckResult,
    QualityCheckResult,
    FinalDecision
)


def get_llm():
    """Initialize and return the LLM."""
    return ChatOpenAI(
        model=MODEL_NAME,
        api_key=OPENAI_API_KEY,
        temperature=0.1  # Low temperature for consistent analysis
    )


class JobExtractionAgent:
    """
    Agent responsible for extracting requirements from job descriptions.
    Identifies hard skills, soft skills, experience requirements, and education needs.
    """
    
    def __init__(self):
        self.llm = get_llm()
        self.structured_llm = self.llm.with_structured_output(JobRequirements)
    
    def extract(self, job_description: str) -> JobRequirements:
        """Extract structured requirements from job description."""
        prompt = JOB_EXTRACTION_PROMPT.format(job_description=job_description)
        
        messages = [
            SystemMessage(content="You are an expert HR analyst. Extract job requirements in the specified structured format."),
            HumanMessage(content=prompt)
        ]
        
        result = self.structured_llm.invoke(messages)
        return result


class ResumeExtractionAgent:
    """
    Agent responsible for extracting candidate information from resumes.
    Identifies skills, experience, education, and achievements.
    """
    
    def __init__(self):
        self.llm = get_llm()
        self.structured_llm = self.llm.with_structured_output(CandidateProfile)
    
    def extract(self, resume: str) -> CandidateProfile:
        """Extract structured profile from resume."""
        prompt = RESUME_EXTRACTION_PROMPT.format(resume=resume)
        
        messages = [
            SystemMessage(content="You are an expert resume analyst. Extract candidate information in the specified structured format."),
            HumanMessage(content=prompt)
        ]
        
        result = self.structured_llm.invoke(messages)
        return result


class SkillMatchingAgent:
    """
    Agent responsible for comparing job requirements with candidate profile.
    Calculates match scores for skills, experience, and education.
    """
    
    def __init__(self):
        self.llm = get_llm()
        self.structured_llm = self.llm.with_structured_output(SkillMatch)
    
    def match(self, job_requirements: dict, candidate_profile: dict) -> SkillMatch:
        """Compare and score candidate against job requirements."""
        prompt = SKILL_MATCHING_PROMPT.format(
            job_requirements=json.dumps(job_requirements, indent=2),
            candidate_profile=json.dumps(candidate_profile, indent=2)
        )
        
        messages = [
            SystemMessage(content="You are a talent acquisition specialist. Provide detailed match analysis in the specified structured format."),
            HumanMessage(content=prompt)
        ]
        
        result = self.structured_llm.invoke(messages)
        return result


class BiasCheckAgent:
    """
    Agent responsible for detecting potential bias in the screening process.
    Ensures fair and compliant hiring practices.
    """
    
    def __init__(self):
        self.llm = get_llm()
        self.structured_llm = self.llm.with_structured_output(BiasCheckResult)
    
    def check(self, job_requirements: dict, candidate_profile: dict, skill_match: dict) -> BiasCheckResult:
        """Analyze screening for potential bias."""
        prompt = BIAS_CHECK_PROMPT.format(
            job_requirements=json.dumps(job_requirements, indent=2),
            candidate_profile=json.dumps(candidate_profile, indent=2),
            skill_match=json.dumps(skill_match, indent=2)
        )
        
        messages = [
            SystemMessage(content="You are an HR compliance expert. Identify any bias concerns in the specified structured format."),
            HumanMessage(content=prompt)
        ]
        
        result = self.structured_llm.invoke(messages)
        return result


class QualityCheckAgent:
    """
    Agent responsible for evaluating resume quality and candidate presentation.
    Assesses structure, clarity, and professionalism.
    """
    
    def __init__(self):
        self.llm = get_llm()
        self.structured_llm = self.llm.with_structured_output(QualityCheckResult)
    
    def check(self, resume: str, candidate_profile: dict) -> QualityCheckResult:
        """Evaluate resume quality."""
        prompt = QUALITY_CHECK_PROMPT.format(
            resume=resume,
            candidate_profile=json.dumps(candidate_profile, indent=2)
        )
        
        messages = [
            SystemMessage(content="You are a senior recruiter. Evaluate resume quality in the specified structured format."),
            HumanMessage(content=prompt)
        ]
        
        result = self.structured_llm.invoke(messages)
        return result


class FinalDecisionAgent:
    """
    Agent responsible for making the final screening decision.
    Aggregates all analysis and provides shortlist/hold/reject decision.
    """
    
    def __init__(self):
        self.llm = get_llm()
        self.structured_llm = self.llm.with_structured_output(FinalDecision)
    
    def decide(
        self,
        job_requirements: dict,
        candidate_profile: dict,
        skill_match: dict,
        bias_check: dict,
        quality_check: dict
    ) -> FinalDecision:
        """Make final screening decision."""
        prompt = FINAL_DECISION_PROMPT.format(
            job_requirements=json.dumps(job_requirements, indent=2),
            candidate_profile=json.dumps(candidate_profile, indent=2),
            skill_match=json.dumps(skill_match, indent=2),
            bias_check=json.dumps(bias_check, indent=2),
            quality_check=json.dumps(quality_check, indent=2)
        )
        
        messages = [
            SystemMessage(content="You are a senior hiring manager. Provide your final decision in the specified structured format."),
            HumanMessage(content=prompt)
        ]
        
        result = self.structured_llm.invoke(messages)
        return result
