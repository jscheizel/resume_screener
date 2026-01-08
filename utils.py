"""
Utility functions for the Resume Screening Application.
"""

from typing import Dict, Any


def get_decision_color(decision: str) -> str:
    """Get the appropriate color for the decision status."""
    colors = {
        "Shortlisted": "#28a745",  # Green
        "On Hold": "#ffc107",       # Yellow/Orange
        "Rejected": "#dc3545"       # Red
    }
    return colors.get(decision, "#6c757d")


def get_score_color(score: float) -> str:
    """Get the appropriate color based on score percentage."""
    if score >= 70:
        return "#28a745"  # Green
    elif score >= 50:
        return "#ffc107"  # Yellow/Orange
    else:
        return "#dc3545"  # Red


def format_skills_list(skills: list, max_display: int = 10) -> str:
    """Format a list of skills for display."""
    if not skills:
        return "None identified"
    
    displayed = skills[:max_display]
    formatted = ", ".join(displayed)
    
    if len(skills) > max_display:
        formatted += f" (+{len(skills) - max_display} more)"
    
    return formatted


def calculate_match_percentage(matched: list, total_required: list) -> float:
    """Calculate the percentage of matched items."""
    if not total_required:
        return 100.0
    return (len(matched) / len(total_required)) * 100


def format_experience_comparison(required: int, actual: int) -> str:
    """Format experience comparison text."""
    if actual >= required:
        return f"✅ {actual} years (Required: {required}+)"
    else:
        diff = required - actual
        return f"⚠️ {actual} years (Required: {required}+, Gap: {diff} years)"


def extract_key_metrics(state: Dict[str, Any]) -> Dict[str, Any]:
    """Extract key metrics from the screening state for display."""
    metrics = {
        "final_score": 0,
        "decision": "Unknown",
        "hard_skills_score": 0,
        "soft_skills_score": 0,
        "experience_score": 0,
        "education_score": 0,
        "fairness_score": 0,
        "quality_score": 0
    }
    
    if state.get("final_decision"):
        metrics["final_score"] = state["final_decision"].get("final_score", 0)
        metrics["decision"] = state["final_decision"].get("decision", "Unknown")
    
    if state.get("skill_match"):
        metrics["hard_skills_score"] = state["skill_match"].get("hard_skills_score", 0)
        metrics["soft_skills_score"] = state["skill_match"].get("soft_skills_score", 0)
        metrics["experience_score"] = state["skill_match"].get("experience_score", 0)
        metrics["education_score"] = state["skill_match"].get("education_score", 0)
    
    if state.get("bias_check"):
        metrics["fairness_score"] = state["bias_check"].get("fairness_score", 0)
    
    if state.get("quality_check"):
        metrics["quality_score"] = state["quality_check"].get("resume_quality_score", 0)
    
    return metrics


def generate_summary_report(state: Dict[str, Any]) -> str:
    """Generate a text summary report of the screening."""
    if state.get("error"):
        return f"❌ Screening Error: {state['error']}"
    
    metrics = extract_key_metrics(state)
    final_decision = state.get("final_decision", {})
    
    report = f"""
📊 RESUME SCREENING REPORT
{'='*50}

🎯 FINAL DECISION: {metrics['decision']}
📈 OVERALL SCORE: {metrics['final_score']:.1f}%

📋 DETAILED SCORES:
• Hard Skills Match: {metrics['hard_skills_score']:.1f}%
• Soft Skills Match: {metrics['soft_skills_score']:.1f}%
• Experience Match: {metrics['experience_score']:.1f}%
• Education Match: {metrics['education_score']:.1f}%
• Resume Quality: {metrics['quality_score']:.1f}%
• Fairness Score: {metrics['fairness_score']:.1f}%

📝 SUMMARY:
{final_decision.get('summary', 'No summary available.')}

✅ KEY STRENGTHS:
{chr(10).join('• ' + s for s in final_decision.get('key_strengths', ['Not available']))}

⚠️ KEY CONCERNS:
{chr(10).join('• ' + c for c in final_decision.get('key_concerns', ['Not available']))}
"""
    
    if final_decision.get('interview_recommendations'):
        report += f"""
💡 INTERVIEW RECOMMENDATIONS:
{chr(10).join('• ' + r for r in final_decision.get('interview_recommendations', []))}
"""
    
    return report
