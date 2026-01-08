"""
Streamlit Application for Multi-Agent Resume Screening System.
Provides an intuitive interface for HR professionals to screen candidates.
"""

import streamlit as st
from graph import run_screening
from utils import (
    get_decision_color,
    get_score_color,
    format_skills_list,
    extract_key_metrics,
    generate_summary_report
)


# ============== Page Configuration ==============
st.set_page_config(
    page_title="AI Resume Screener",
    page_icon="📄",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ============== Custom CSS ==============
st.markdown("""
<style>
    /* Main container styling */
    .main {
        padding: 1rem;
    }
    
    /* Header styling */
    .main-header {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 2rem;
        border-radius: 15px;
        margin-bottom: 2rem;
        text-align: center;
        color: white;
    }
    
    .main-header h1 {
        margin: 0;
        font-size: 2.5rem;
        font-weight: 700;
    }
    
    .main-header p {
        margin-top: 0.5rem;
        opacity: 0.9;
        font-size: 1.1rem;
    }
    
    /* Score card styling */
    .score-card {
        background: linear-gradient(145deg, #1e1e2e, #2d2d44);
        border-radius: 15px;
        padding: 2rem;
        text-align: center;
        box-shadow: 0 10px 40px rgba(0, 0, 0, 0.3);
        border: 1px solid rgba(255, 255, 255, 0.1);
    }
    
    .score-value {
        font-size: 4rem;
        font-weight: 800;
        margin: 0.5rem 0;
    }
    
    .score-label {
        font-size: 1rem;
        text-transform: uppercase;
        letter-spacing: 2px;
        opacity: 0.7;
    }
    
    /* Decision badge styling */
    .decision-badge {
        display: inline-block;
        padding: 0.75rem 2rem;
        border-radius: 50px;
        font-weight: 700;
        font-size: 1.2rem;
        text-transform: uppercase;
        letter-spacing: 1px;
        margin-top: 1rem;
    }
    
    /* Metric card styling */
    .metric-card {
        background: rgba(255, 255, 255, 0.05);
        border-radius: 12px;
        padding: 1.5rem;
        margin: 0.5rem 0;
        border: 1px solid rgba(255, 255, 255, 0.1);
        transition: transform 0.2s ease;
    }
    
    .metric-card:hover {
        transform: translateY(-2px);
    }
    
    .metric-title {
        font-size: 0.85rem;
        text-transform: uppercase;
        letter-spacing: 1px;
        opacity: 0.7;
        margin-bottom: 0.5rem;
    }
    
    .metric-value {
        font-size: 2rem;
        font-weight: 700;
    }
    
    /* Progress bar styling */
    .progress-container {
        background: rgba(255, 255, 255, 0.1);
        border-radius: 10px;
        height: 10px;
        margin-top: 0.5rem;
        overflow: hidden;
    }
    
    .progress-bar {
        height: 100%;
        border-radius: 10px;
        transition: width 0.5s ease;
    }
    
    /* Section styling */
    .section-header {
        font-size: 1.3rem;
        font-weight: 600;
        margin: 2rem 0 1rem 0;
        padding-bottom: 0.5rem;
        border-bottom: 2px solid rgba(102, 126, 234, 0.5);
    }
    
    /* Skills tag styling */
    .skill-tag {
        display: inline-block;
        background: rgba(102, 126, 234, 0.2);
        color: #a5b4fc;
        padding: 0.3rem 0.8rem;
        border-radius: 20px;
        margin: 0.2rem;
        font-size: 0.85rem;
        border: 1px solid rgba(102, 126, 234, 0.3);
    }
    
    .skill-tag.matched {
        background: rgba(40, 167, 69, 0.2);
        color: #7dcea0;
        border-color: rgba(40, 167, 69, 0.3);
    }
    
    .skill-tag.missing {
        background: rgba(220, 53, 69, 0.2);
        color: #f1948a;
        border-color: rgba(220, 53, 69, 0.3);
    }
    
    /* Alert styling */
    .alert-info {
        background: rgba(102, 126, 234, 0.1);
        border-left: 4px solid #667eea;
        padding: 1rem;
        border-radius: 0 10px 10px 0;
        margin: 1rem 0;
    }
    
    .alert-warning {
        background: rgba(255, 193, 7, 0.1);
        border-left: 4px solid #ffc107;
        padding: 1rem;
        border-radius: 0 10px 10px 0;
        margin: 1rem 0;
    }
    
    /* Input area styling */
    .stTextArea textarea {
        background: rgba(255, 255, 255, 0.05);
        border: 1px solid rgba(255, 255, 255, 0.1);
        border-radius: 10px;
        color: white;
    }
    
    .stTextArea textarea:focus {
        border-color: #667eea;
        box-shadow: 0 0 0 2px rgba(102, 126, 234, 0.2);
    }
    
    /* Button styling */
    .stButton > button {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        border: none;
        padding: 0.75rem 2rem;
        border-radius: 50px;
        font-weight: 600;
        font-size: 1rem;
        width: 100%;
        transition: all 0.3s ease;
    }
    
    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 5px 20px rgba(102, 126, 234, 0.4);
    }
    
    /* Expander styling */
    .streamlit-expanderHeader {
        background: rgba(255, 255, 255, 0.05);
        border-radius: 10px;
    }
    
    /* Sidebar styling */
    .css-1d391kg {
        background: linear-gradient(180deg, #1a1a2e 0%, #16213e 100%);
    }
    
    /* Hide Streamlit branding */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
</style>
""", unsafe_allow_html=True)


# ============== Sidebar ==============
with st.sidebar:
    st.markdown("### 🔧 Settings")
    st.markdown("---")
    
    st.markdown("#### About This Tool")
    st.markdown("""
    This AI-powered resume screening system uses multiple specialized agents to:
    
    📋 **Extract** requirements from job descriptions
    
    👤 **Analyze** candidate resumes
    
    🎯 **Match** skills and experience
    
    ⚖️ **Check** for potential bias
    
    ✅ **Evaluate** resume quality
    
    📊 **Generate** hiring recommendations
    """)
    
    st.markdown("---")
    
    st.markdown("#### Scoring Thresholds")
    st.markdown("""
    - 🟢 **≥70%**: Shortlisted
    - 🟡 **50-69%**: On Hold
    - 🔴 **<50%**: Rejected
    """)
    
    st.markdown("---")
    
    st.markdown("#### Weights")
    st.markdown("""
    - Hard Skills: 30%
    - Soft Skills: 20%
    - Experience: 25%
    - Education: 15%
    - Compatibility: 10%
    """)


# ============== Main Content ==============

# Header
st.markdown("""
<div class="main-header">
    <h1>🤖 AI Resume Screener</h1>
    <p>Multi-Agent Resume Screening powered by LangGraph & GPT</p>
</div>
""", unsafe_allow_html=True)

# Input Section
col_job, col_resume = st.columns(2)

with col_job:
    st.markdown("### 📋 Job Description")
    job_description = st.text_area(
        label="Job Description",
        placeholder="Paste the job description here...\n\nInclude:\n• Required skills\n• Experience requirements\n• Education requirements\n• Responsibilities",
        height=350,
        label_visibility="collapsed"
    )

with col_resume:
    st.markdown("### 👤 Candidate Resume")
    resume = st.text_area(
        label="Resume",
        placeholder="Paste the candidate's resume here...\n\nInclude:\n• Contact information\n• Summary/Objective\n• Work experience\n• Education\n• Skills",
        height=350,
        label_visibility="collapsed"
    )

# Screen Button
st.markdown("<br>", unsafe_allow_html=True)
col1, col2, col3 = st.columns([1, 2, 1])
with col2:
    screen_button = st.button("🚀 Start AI Screening", use_container_width=True)

# ============== Processing & Results ==============
if screen_button:
    if not job_description.strip():
        st.error("⚠️ Please provide a job description.")
    elif not resume.strip():
        st.error("⚠️ Please provide a candidate resume.")
    else:
        # Create progress indicators
        progress_container = st.container()
        
        with progress_container:
            st.markdown("---")
            st.markdown("### 🔄 Processing...")
            
            progress_bar = st.progress(0)
            status_text = st.empty()
            
            # Define stages for progress updates
            stages = [
                ("📋 Extracting job requirements...", 15),
                ("👤 Analyzing candidate resume...", 30),
                ("🎯 Matching skills and experience...", 50),
                ("⚖️ Performing bias check...", 70),
                ("✅ Evaluating resume quality...", 85),
                ("📊 Generating final decision...", 100)
            ]
            
            try:
                # Update progress manually (since actual processing is in graph)
                status_text.markdown(f"**{stages[0][0]}**")
                progress_bar.progress(stages[0][1])
                
                # Run the screening pipeline
                result = run_screening(job_description, resume)
                
                # Update to complete
                progress_bar.progress(100)
                status_text.markdown("**✅ Screening Complete!**")
                
                # Check for errors
                if result.get("error"):
                    st.error(f"❌ Error during screening: {result['error']}")
                else:
                    # Clear progress indicators
                    progress_container.empty()
                    
                    st.markdown("---")
                    
                    # Extract metrics
                    metrics = extract_key_metrics(result)
                    final_decision = result.get("final_decision", {})
                    skill_match = result.get("skill_match", {})
                    bias_check = result.get("bias_check", {})
                    quality_check = result.get("quality_check", {})
                    job_requirements = result.get("job_requirements", {})
                    candidate_profile = result.get("candidate_profile", {})
                    
                    # ====== RESULTS SECTION ======
                    
                    # Main Score Display
                    st.markdown("### 📊 Screening Results")
                    
                    col_score, col_decision = st.columns([1, 1])
                    
                    with col_score:
                        score_color = get_score_color(metrics["final_score"])
                        st.markdown(f"""
                        <div class="score-card">
                            <div class="score-label">Overall Score</div>
                            <div class="score-value" style="color: {score_color};">
                                {metrics['final_score']:.0f}%
                            </div>
                            <div class="progress-container">
                                <div class="progress-bar" style="width: {metrics['final_score']}%; background: {score_color};"></div>
                            </div>
                        </div>
                        """, unsafe_allow_html=True)
                    
                    with col_decision:
                        decision_color = get_decision_color(metrics["decision"])
                        decision_emoji = {
                            "Shortlisted": "✅",
                            "On Hold": "⏸️",
                            "Rejected": "❌"
                        }.get(metrics["decision"], "❓")
                        
                        st.markdown(f"""
                        <div class="score-card">
                            <div class="score-label">Final Decision</div>
                            <div style="font-size: 3rem; margin: 1rem 0;">{decision_emoji}</div>
                            <div class="decision-badge" style="background: {decision_color}; color: white;">
                                {metrics['decision']}
                            </div>
                        </div>
                        """, unsafe_allow_html=True)
                    
                    st.markdown("<br>", unsafe_allow_html=True)
                    
                    # Detailed Scores
                    st.markdown("### 📈 Detailed Scores")
                    
                    score_cols = st.columns(4)
                    
                    scores_data = [
                        ("Hard Skills", metrics["hard_skills_score"], "🔧"),
                        ("Soft Skills", metrics["soft_skills_score"], "💬"),
                        ("Experience", metrics["experience_score"], "💼"),
                        ("Education", metrics["education_score"], "🎓")
                    ]
                    
                    for col, (label, score, emoji) in zip(score_cols, scores_data):
                        with col:
                            color = get_score_color(score)
                            st.markdown(f"""
                            <div class="metric-card">
                                <div class="metric-title">{emoji} {label}</div>
                                <div class="metric-value" style="color: {color};">{score:.0f}%</div>
                                <div class="progress-container">
                                    <div class="progress-bar" style="width: {score}%; background: {color};"></div>
                                </div>
                            </div>
                            """, unsafe_allow_html=True)
                    
                    st.markdown("<br>", unsafe_allow_html=True)
                    
                    # Additional Metrics
                    col_quality, col_fairness = st.columns(2)
                    
                    with col_quality:
                        color = get_score_color(metrics["quality_score"])
                        st.markdown(f"""
                        <div class="metric-card">
                            <div class="metric-title">📝 Resume Quality</div>
                            <div class="metric-value" style="color: {color};">{metrics['quality_score']:.0f}%</div>
                        </div>
                        """, unsafe_allow_html=True)
                    
                    with col_fairness:
                        color = get_score_color(metrics["fairness_score"])
                        st.markdown(f"""
                        <div class="metric-card">
                            <div class="metric-title">⚖️ Fairness Score</div>
                            <div class="metric-value" style="color: {color};">{metrics['fairness_score']:.0f}%</div>
                        </div>
                        """, unsafe_allow_html=True)
                    
                    st.markdown("---")
                    
                    # Summary
                    st.markdown("### 📝 Summary")
                    st.markdown(f"""
                    <div class="alert-info">
                        {final_decision.get('summary', 'No summary available.')}
                    </div>
                    """, unsafe_allow_html=True)
                    
                    # Key Strengths & Concerns
                    col_str, col_con = st.columns(2)
                    
                    with col_str:
                        st.markdown("#### ✅ Key Strengths")
                        strengths = final_decision.get('key_strengths', [])
                        if strengths:
                            for s in strengths:
                                st.markdown(f"• {s}")
                        else:
                            st.markdown("*No key strengths identified*")
                    
                    with col_con:
                        st.markdown("#### ⚠️ Key Concerns")
                        concerns = final_decision.get('key_concerns', [])
                        if concerns:
                            for c in concerns:
                                st.markdown(f"• {c}")
                        else:
                            st.markdown("*No major concerns identified*")
                    
                    # Skills Analysis
                    st.markdown("---")
                    
                    with st.expander("🎯 Skills Analysis", expanded=False):
                        col_matched, col_missing = st.columns(2)
                        
                        with col_matched:
                            st.markdown("**✅ Matched Hard Skills**")
                            matched_hard = skill_match.get('matched_hard_skills', [])
                            if matched_hard:
                                skills_html = " ".join([f'<span class="skill-tag matched">{s}</span>' for s in matched_hard])
                                st.markdown(skills_html, unsafe_allow_html=True)
                            else:
                                st.markdown("*None*")
                            
                            st.markdown("<br>", unsafe_allow_html=True)
                            
                            st.markdown("**✅ Matched Soft Skills**")
                            matched_soft = skill_match.get('matched_soft_skills', [])
                            if matched_soft:
                                skills_html = " ".join([f'<span class="skill-tag matched">{s}</span>' for s in matched_soft])
                                st.markdown(skills_html, unsafe_allow_html=True)
                            else:
                                st.markdown("*None*")
                        
                        with col_missing:
                            st.markdown("**❌ Missing Hard Skills**")
                            missing_hard = skill_match.get('missing_hard_skills', [])
                            if missing_hard:
                                skills_html = " ".join([f'<span class="skill-tag missing">{s}</span>' for s in missing_hard])
                                st.markdown(skills_html, unsafe_allow_html=True)
                            else:
                                st.markdown("*None - All requirements met!*")
                            
                            st.markdown("<br>", unsafe_allow_html=True)
                            
                            st.markdown("**❌ Missing Soft Skills**")
                            missing_soft = skill_match.get('missing_soft_skills', [])
                            if missing_soft:
                                skills_html = " ".join([f'<span class="skill-tag missing">{s}</span>' for s in missing_soft])
                                st.markdown(skills_html, unsafe_allow_html=True)
                            else:
                                st.markdown("*None - All requirements met!*")
                    
                    # Bias Check Results
                    with st.expander("⚖️ Bias Check Details", expanded=False):
                        bias_detected = bias_check.get('bias_detected', False)
                        
                        if bias_detected:
                            st.warning("⚠️ Potential bias concerns detected")
                            st.markdown("**Concerns:**")
                            for concern in bias_check.get('bias_concerns', []):
                                st.markdown(f"• {concern}")
                        else:
                            st.success("✅ No significant bias detected in the screening process")
                        
                        if bias_check.get('recommendations'):
                            st.markdown("**Recommendations:**")
                            for rec in bias_check.get('recommendations', []):
                                st.markdown(f"• {rec}")
                    
                    # Quality Check Results
                    with st.expander("📝 Resume Quality Details", expanded=False):
                        col_qstr, col_qiss = st.columns(2)
                        
                        with col_qstr:
                            st.markdown("**Strengths:**")
                            for s in quality_check.get('strengths', []):
                                st.markdown(f"• {s}")
                        
                        with col_qiss:
                            st.markdown("**Issues Found:**")
                            issues = quality_check.get('issues_found', [])
                            if issues:
                                for i in issues:
                                    st.markdown(f"• {i}")
                            else:
                                st.markdown("*No significant issues*")
                        
                        if quality_check.get('improvement_suggestions'):
                            st.markdown("**Improvement Suggestions:**")
                            for s in quality_check.get('improvement_suggestions', []):
                                st.markdown(f"• {s}")
                    
                    # Interview Recommendations
                    if metrics["decision"] == "Shortlisted" and final_decision.get('interview_recommendations'):
                        st.markdown("---")
                        st.markdown("### 💡 Interview Recommendations")
                        for rec in final_decision.get('interview_recommendations', []):
                            st.markdown(f"• {rec}")
                    
                    # Extracted Data
                    st.markdown("---")
                    
                    with st.expander("📋 Extracted Job Requirements", expanded=False):
                        st.json(job_requirements)
                    
                    with st.expander("👤 Extracted Candidate Profile", expanded=False):
                        st.json(candidate_profile)
                    
                    # Download Report
                    st.markdown("---")
                    report = generate_summary_report(result)
                    st.download_button(
                        label="📥 Download Full Report",
                        data=report,
                        file_name="screening_report.txt",
                        mime="text/plain"
                    )
                    
            except Exception as e:
                st.error(f"❌ An error occurred: {str(e)}")
                st.markdown("Please check your API key and try again.")

# Footer
st.markdown("---")
st.markdown("""
<div style="text-align: center; opacity: 0.7; padding: 1rem;">
    <p>🤖 Powered by LangGraph & GPT | Multi-Agent Resume Screening System</p>
</div>
""", unsafe_allow_html=True)
