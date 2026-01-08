"""
Configuration module for the Resume Screening Application.
Handles environment variables and model settings.
"""

import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# OpenAI Configuration
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
MODEL_NAME = "gpt-4o-mini"  # Cost-effective model for this use case

# Scoring thresholds
SHORTLIST_THRESHOLD = 70  # Score >= 70% -> Shortlisted
HOLD_THRESHOLD = 50       # Score >= 50% and < 70% -> On Hold
# Score < 50% -> Rejected

# Agent weights for final score calculation
WEIGHTS = {
    "hard_skills_match": 0.30,      # 30% weight
    "soft_skills_match": 0.20,      # 20% weight
    "experience_match": 0.25,       # 25% weight
    "education_match": 0.15,        # 15% weight
    "overall_compatibility": 0.10   # 10% weight
}
