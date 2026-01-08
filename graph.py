"""
LangGraph workflow definition for the Resume Screening pipeline.
Defines nodes and edges for the multi-agent screening process.
"""

from typing import Dict, Any
from langgraph.graph import StateGraph, END

from models import GraphState
from agents import (
    JobExtractionAgent,
    ResumeExtractionAgent,
    SkillMatchingAgent,
    BiasCheckAgent,
    QualityCheckAgent,
    FinalDecisionAgent
)


# Initialize agents
job_extraction_agent = JobExtractionAgent()
resume_extraction_agent = ResumeExtractionAgent()
skill_matching_agent = SkillMatchingAgent()
bias_check_agent = BiasCheckAgent()
quality_check_agent = QualityCheckAgent()
final_decision_agent = FinalDecisionAgent()


# ============== Node Functions ==============

def extract_job_requirements(state: GraphState) -> Dict[str, Any]:
    """Node: Extract requirements from job description."""
    try:
        result = job_extraction_agent.extract(state["job_description"])
        return {
            "job_requirements": result.model_dump(),
            "current_step": "job_extraction_complete"
        }
    except Exception as e:
        return {"error": f"Job extraction failed: {str(e)}"}


def extract_candidate_profile(state: GraphState) -> Dict[str, Any]:
    """Node: Extract profile from candidate resume."""
    try:
        result = resume_extraction_agent.extract(state["resume"])
        return {
            "candidate_profile": result.model_dump(),
            "current_step": "resume_extraction_complete"
        }
    except Exception as e:
        return {"error": f"Resume extraction failed: {str(e)}"}


def match_skills(state: GraphState) -> Dict[str, Any]:
    """Node: Match candidate skills against job requirements."""
    try:
        result = skill_matching_agent.match(
            state["job_requirements"],
            state["candidate_profile"]
        )
        return {
            "skill_match": result.model_dump(),
            "current_step": "skill_matching_complete"
        }
    except Exception as e:
        return {"error": f"Skill matching failed: {str(e)}"}


def check_bias(state: GraphState) -> Dict[str, Any]:
    """Node: Check for potential bias in the screening process."""
    try:
        result = bias_check_agent.check(
            state["job_requirements"],
            state["candidate_profile"],
            state["skill_match"]
        )
        return {
            "bias_check": result.model_dump(),
            "current_step": "bias_check_complete"
        }
    except Exception as e:
        return {"error": f"Bias check failed: {str(e)}"}


def check_quality(state: GraphState) -> Dict[str, Any]:
    """Node: Evaluate resume quality."""
    try:
        result = quality_check_agent.check(
            state["resume"],
            state["candidate_profile"]
        )
        return {
            "quality_check": result.model_dump(),
            "current_step": "quality_check_complete"
        }
    except Exception as e:
        return {"error": f"Quality check failed: {str(e)}"}


def make_final_decision(state: GraphState) -> Dict[str, Any]:
    """Node: Make the final screening decision."""
    try:
        result = final_decision_agent.decide(
            state["job_requirements"],
            state["candidate_profile"],
            state["skill_match"],
            state["bias_check"],
            state["quality_check"]
        )
        return {
            "final_decision": result.model_dump(),
            "current_step": "decision_complete"
        }
    except Exception as e:
        return {"error": f"Final decision failed: {str(e)}"}


def should_continue(state: GraphState) -> str:
    """Determine next step based on current state."""
    if state.get("error"):
        return "error"
    return "continue"


# ============== Build Graph ==============

def create_screening_graph() -> StateGraph:
    """Create and compile the resume screening workflow graph."""
    
    # Initialize the graph with state schema
    workflow = StateGraph(GraphState)
    
    # Add nodes (node names must not conflict with state keys)
    workflow.add_node("extract_job", extract_job_requirements)
    workflow.add_node("extract_resume", extract_candidate_profile)
    workflow.add_node("match_skills", match_skills)
    workflow.add_node("check_bias", check_bias)
    workflow.add_node("check_quality", check_quality)
    workflow.add_node("make_decision", make_final_decision)
    
    # Set entry point
    workflow.set_entry_point("extract_job")
    
    # Add edges - Sequential flow with parallel extraction
    # Job and Resume extraction happen first
    workflow.add_edge("extract_job", "extract_resume")
    
    # After extraction, perform skill matching
    workflow.add_edge("extract_resume", "match_skills")
    
    # After matching, run bias and quality checks
    workflow.add_edge("match_skills", "check_bias")
    workflow.add_edge("check_bias", "check_quality")
    
    # Finally, make the decision
    workflow.add_edge("check_quality", "make_decision")
    
    # End after final decision
    workflow.add_edge("make_decision", END)
    
    # Compile the graph
    compiled_graph = workflow.compile()
    
    return compiled_graph


def run_screening(job_description: str, resume: str) -> Dict[str, Any]:
    """
    Run the complete resume screening pipeline.
    
    Args:
        job_description: The job description text
        resume: The candidate's resume text
        
    Returns:
        Dictionary containing all screening results
    """
    # Create initial state
    initial_state: GraphState = {
        "job_description": job_description,
        "resume": resume,
        "job_requirements": None,
        "candidate_profile": None,
        "skill_match": None,
        "bias_check": None,
        "quality_check": None,
        "final_decision": None,
        "current_step": "initialized",
        "error": None
    }
    
    # Create and run the graph
    graph = create_screening_graph()
    result = graph.invoke(initial_state)
    
    return result
