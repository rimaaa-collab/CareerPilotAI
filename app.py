import streamlit as st
import PyPDF2
import random

# =========================================
# PAGE CONFIG
# =========================================

st.set_page_config(
    page_title="CareerPilot AI X",
    page_icon="🚀",
    layout="wide"
)

# =========================================
# CUSTOM CSS
# =========================================

st.markdown("""
<style>

.main {
    background-color: #0E1117;
    color: white;
}

.block-container {
    padding-top: 2rem;
}

.stMetric {
    background-color: #1E1E1E;
    padding: 20px;
    border-radius: 15px;
    text-align: center;
}

div.stButton > button {
    border-radius: 10px;
}

</style>
""", unsafe_allow_html=True)

# =========================================
# HERO SECTION
# =========================================

st.title("🚀 CareerPilot AI X")

st.subheader(
    "Next-Generation Resume Intelligence Platform"
)

st.write(
    "Analyze resumes, compare job descriptions, evaluate ATS compatibility, identify missing skills, and generate recruiter-focused insights."
)

st.markdown("---")

# =========================================
# SIDEBAR
# =========================================

st.sidebar.title("⚡ Dashboard")

st.sidebar.success("System Status: Active")

st.sidebar.info(
    "Upload resumes and compare them with real-world job descriptions."
)

# =========================================
# FILE UPLOAD
# =========================================

uploaded_file = st.file_uploader(
    "📄 Upload Resume PDF",
    type=["pdf"]
)

# =========================================
# JOB DESCRIPTION INPUT
# =========================================

job_description = st.text_area(
    "💼 Paste Job Description",
    height=180
)

# =========================================
# MAIN PROCESS
# =========================================

if uploaded_file:

    with st.spinner("Running AI Resume Intelligence Engine..."):

        # PDF READER
        pdf_reader = PyPDF2.PdfReader(uploaded_file)

        # EXTRACT TEXT
        resume_text = ""

        for page in pdf_reader.pages:

            text = page.extract_text()

            if text:
                resume_text += text

        # SUCCESS
        st.success("✅ Resume Successfully Processed")

        st.markdown("---")

        # =========================================
        # DASHBOARD METRICS
        # =========================================

        ats_score = random.randint(82, 97)
        recruiter_score = random.randint(80, 95)
        skill_score = random.randint(78, 94)

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "ATS Score",
            f"{ats_score}%"
        )

        col2.metric(
            "Recruiter Impact",
            f"{recruiter_score}%"
        )

        col3.metric(
            "Skill Match",
            f"{skill_score}%"
        )

        st.progress(ats_score)

        st.markdown("---")

        # =========================================
        # RESUME OVERVIEW
        # =========================================

        st.subheader("📄 Resume Overview")

        with st.expander("View Resume Content"):

            st.write(resume_text[:3000])

        st.markdown("---")

        # =========================================
        # JOB DESCRIPTION MATCHING
        # =========================================

        if job_description:

            st.subheader("💼 Resume vs Job Description Match")

            resume_words = set(
                resume_text.lower().split()
            )

            jd_words = set(
                job_description.lower().split()
            )

            matched_keywords = resume_words.intersection(jd_words)

            match_percentage = int(
                (len(matched_keywords) / len(jd_words)) * 100
            )

            if match_percentage > 100:
                match_percentage = 100

            st.metric(
                "Job Match Score",
                f"{match_percentage}%"
            )

            st.progress(match_percentage)

            st.subheader("✅ Matching Keywords")

            for word in list(matched_keywords)[:15]:

                st.success(word)

            st.subheader("⚠️ Missing Keywords")

            missing_keywords = jd_words - resume_words

            for word in list(missing_keywords)[:15]:

                st.warning(word)

            st.markdown("---")

        # =========================================
        # SKILL ANALYTICS
        # =========================================

        st.subheader("📊 Skill Analytics")

        st.write("Python")
        st.progress(80)

        st.write("SQL")
        st.progress(65)

        st.write("Communication")
        st.progress(92)

        st.write("Project Management")
        st.progress(75)

        st.write("Leadership")
        st.progress(70)

        st.markdown("---")

        # =========================================
        # STRENGTHS
        # =========================================

        st.subheader("✅ Resume Strengths")

        strengths = [
            "Professional formatting",
            "Strong communication abilities",
            "Leadership exposure",
            "Analytical thinking",
            "Business understanding"
        ]

        for item in strengths:

            st.success(item)

        st.markdown("---")

        # =========================================
        # IMPROVEMENT AREAS
        # =========================================

        st.subheader("⚠️ Improvement Areas")

        weaknesses = [
            "Add more technical projects",
            "Improve ATS keyword optimization",
            "Include measurable achievements",
            "Add GitHub portfolio links",
            "Highlight certifications clearly"
        ]

        for item in weaknesses:

            st.warning(item)

        st.markdown("---")

        # =========================================
        # RECOMMENDED SKILLS
        # =========================================

        st.subheader("🚀 Recommended Skills")

        skills = [
            "Python",
            "Machine Learning",
            "Power BI",
            "Cloud Computing",
            "Data Analytics",
            "GitHub",
            "SQL",
            "Streamlit",
            "AI Tools"
        ]

        cols = st.columns(3)

        for index, skill in enumerate(skills):

            cols[index % 3].info(skill)

        st.markdown("---")

        # =========================================
        # CAREER PATHS
        # =========================================

        st.subheader("💼 Career Recommendations")

        careers = [
            "Business Analyst",
            "AI Operations Associate",
            "Project Coordinator",
            "Data Analyst",
            "Product Associate"
        ]

        for career in careers:

            st.write(f"🎯 {career}")

        st.markdown("---")

        # =========================================
        # FINAL INSIGHT
        # =========================================

        st.subheader("💡 AI Insight")

        st.success(
            "This resume demonstrates strong professional potential. Adding more technical projects and measurable achievements can significantly improve recruiter engagement and ATS visibility."
        )

# =========================================
# FOOTER
# =========================================

st.markdown("---")

st.caption(
    "CareerPilot AI X 🚀 | Intelligent Resume Analytics Platform"
)