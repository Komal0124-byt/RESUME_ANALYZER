import streamlit as st
import PyPDF2
import matplotlib.pyplot as plt

st.set_page_config(page_title="AI Resume Analyser", layout="wide")

st.title("AI Resume Analyser")
st.write("Upload resume(s) and get complete analysis")

# SKILLS DATABASE
skills_list = [
    "python", "java", "c++", "html", "css",
    "javascript", "react", "node.js",
    "express", "mongodb", "mysql"
]

categories = {
    "Programming": ["python", "java", "c++"],
    "Web Development": ["html", "css", "javascript", "react"],
    "Backend": ["node.js", "express"],
    "Database": ["mongodb", "mysql"]
}

# PDF TEXT EXTRACTION
def extract_text_from_pdf(file):
    reader = PyPDF2.PdfReader(file)
    text = ""
    for page in reader.pages:
        page_text = page.extract_text()
        if page_text:
            text += page_text
    return text.lower()

# FILE UPLOAD
uploaded_files = st.file_uploader(
    "Upload Resume(s) (PDF)",
    type=["pdf"],
    accept_multiple_files=True
)

# JOB DESCRIPTION INPUT
st.subheader("Job Description Matching")
job_description = st.text_area("Paste Job Description Here")

# MAIN LOGIC
if uploaded_files:

    st.subheader("Resume Comparison")

    results = []

    for file in uploaded_files:
        resume_text = extract_text_from_pdf(file)
        found_skills = [skill for skill in skills_list if skill in resume_text]
        match_percentage = (len(found_skills) / len(skills_list)) * 100
        results.append((file.name, match_percentage))

    for name, percent in results:
        st.write(f"{name} - {percent:.2f}%")

    # DETAILED ANALYSIS (FIRST RESUME)
    selected_file = uploaded_files[0]
    resume_text = extract_text_from_pdf(selected_file)

    found_skills = [skill for skill in skills_list if skill in resume_text]
    missing_skills = [skill for skill in skills_list if skill not in found_skills]

    score = len(found_skills) * 10
    match_percentage = (len(found_skills) / len(skills_list)) * 100

    # DASHBOARD METRICS
    st.subheader("Dashboard Overview")

    if match_percentage >= 80:
        ranking = "Advanced"
    elif match_percentage >= 60:
        ranking = "Intermediate"
    elif match_percentage >= 40:
        ranking = "Beginner"
    else:
        ranking = "Needs Improvement"

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Resume Score", score)

    with col2:
        st.metric("Match %", f"{match_percentage:.2f}%")

    with col3:
        st.metric("Ranking", ranking)

    # STRENGTH BAR
    st.subheader("Resume Strength")
    st.progress(int(match_percentage))

    # CATEGORY ANALYSIS
    st.subheader("Category Wise Skill Analysis")

    for category, skills in categories.items():
        matched = len([s for s in skills if s in found_skills])
        category_percentage = (matched / len(skills)) * 100
        st.write(f"{category} ({matched}/{len(skills)})")
        st.progress(int(category_percentage))

    # PIE CHART
    st.subheader("Skills Distribution Chart")

    labels = ["Matched", "Missing"]
    sizes = [len(found_skills), len(missing_skills)]

    fig, ax = plt.subplots()
    ax.pie(sizes, labels=labels, autopct="%1.1f%%")
    ax.axis("equal")
    st.pyplot(fig)

    # JOB DESCRIPTION MATCHING
    if job_description:
        jd_text = job_description.lower()
        jd_skills = [skill for skill in skills_list if skill in jd_text]
        matched_with_jd = [skill for skill in found_skills if skill in jd_skills]

        if jd_skills:
            jd_match_percentage = (len(matched_with_jd) / len(jd_skills)) * 100
        else:
            jd_match_percentage = 0

        st.subheader("Job Description Match Score")
        st.progress(int(jd_match_percentage))
        st.write(f"{jd_match_percentage:.2f}% match with job description")

        missing_for_job = [skill for skill in jd_skills if skill not in found_skills]

        if missing_for_job:
            st.write("Skills missing for this job:")
            st.write(missing_for_job)

    # ATS KEYWORD DENSITY
    st.subheader("ATS Keyword Density")

    for skill in skills_list:
        count = resume_text.count(skill)
        if count > 0:
            st.write(f"{skill} : {count} times")

    # AI STYLE SUGGESTIONS
    st.subheader("Resume Improvement Suggestions")

    if match_percentage >= 75:
        suggestion = "Your resume is strong. Add measurable achievements and quantified results."
    elif match_percentage >= 50:
        suggestion = f"Improve by adding skills like {', '.join(missing_skills[:3])}."
    else:
        suggestion = f"Add core skills such as {', '.join(missing_skills[:5])} and relevant projects."

    st.info(suggestion)

    if missing_skills:
        for skill in missing_skills[:5]:
            st.write(f"• Add a project demonstrating experience in {skill}.")

    # DOWNLOAD REPORT
    st.subheader("Download Analysis Report")

    report = f"""
AI Resume Analysis Report
-------------------------
Detected Skills: {', '.join(found_skills)}
Missing Skills: {', '.join(missing_skills)}
Skill Match Percentage: {match_percentage:.2f}%
Resume Score: {score}
Ranking: {ranking}
Suggestion: {suggestion}
"""

    st.download_button(
        label="Download Report",
        data=report,
        file_name="resume_analysis_report.txt",
        mime="text/plain"
    ) 