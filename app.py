import streamlit as st
import pandas as pd
from pdf_parser import extract_text
from matcher import match_resume

st.set_page_config(
    page_title="AI Resume Screening System",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 AI Resume Screening System")

# Job Description Input
job_description = st.text_area(
    "📋 Enter Job Description",
    height=150
)

# Multiple Resume Upload
uploaded_files = st.file_uploader(
    "📄 Upload Resumes",
    type=["pdf"],
    accept_multiple_files=True
)

# Process Resumes
if uploaded_files and job_description:

    results = []

    for uploaded_file in uploaded_files:

        # Extract Resume Text
        resume_text = extract_text(uploaded_file)

        # Calculate Match Score
        score = match_resume(
            job_description,
            resume_text
        )

        # Shortlist Decision
        status = (
            "✅ Shortlisted"
            if score >= 70
            else "❌ Rejected"
        )

        # Store Results
        results.append({
            "Resume Name": uploaded_file.name,
            "Match Score (%)": score,
            "Status": status
        })

    # Create DataFrame
    df = pd.DataFrame(results)

    # Sort by Match Score
    df = df.sort_values(
        by="Match Score (%)",
        ascending=False
    )

    st.subheader("🏆 Resume Ranking")

    st.dataframe(
        df,
        use_container_width=True
    )

    # Best Candidate
    st.subheader("🥇 Best Candidate")

    best_candidate = df.iloc[0]

    st.success(
        f"""
        Resume: {best_candidate['Resume Name']}
        
        Match Score: {best_candidate['Match Score (%)']}%
        """
    )