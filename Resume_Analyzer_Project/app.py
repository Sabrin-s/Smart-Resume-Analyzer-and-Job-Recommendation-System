import streamlit as st
from resume_parser import extract_text_from_pdf
from skill_matcher import extract_skills, calculate_score
from job_data import job_roles

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="Smart Resume Analyzer",
    page_icon="🧠",
    layout="centered"
)

# ---------------- CUSTOM CSS ----------------
st.markdown("""
<style>
.main {
    background-color: #f8f9fa;
}
.big-font {
    font-size:22px !important;
    font-weight:600;
}
.card {
    background-color:#ffffff;
    padding:15px;
    border-radius:12px;
    box-shadow: 0px 4px 10px rgba(0,0,0,0.08);
    margin-bottom:15px;
}
.highlight {
    color:#2b7cff;
    font-weight:700;
}
</style>
""", unsafe_allow_html=True)

# ---------------- HEADER ----------------
st.markdown("<h1 style='text-align:center;'>📄 Smart Resume Analyzer</h1>", unsafe_allow_html=True)
st.markdown(
    "<p style='text-align:center;'>AI-powered resume insights, job matching & skill gap analysis</p>",
    unsafe_allow_html=True
)

st.markdown("---")

# ---------------- FILE UPLOAD ----------------
st.markdown("### 📤 Upload Your Resume")
uploaded_file = st.file_uploader(
    "Upload PDF resume and get instant insights",
    type=["pdf"]
)

# ================= MAIN LOGIC =================
if uploaded_file:
    resume_text = extract_text_from_pdf(uploaded_file)

    # -------- SKILLS --------
    st.markdown("## ✅ Extracted Skills")

    all_skills = set(skill for skills in job_roles.values() for skill in skills)
    found_skills = extract_skills(resume_text, all_skills)

    with st.container():
        st.markdown("<div class='card'>", unsafe_allow_html=True)
        if found_skills:
            st.success(", ".join(found_skills))
        else:
            st.warning("No technical skills detected")
        st.markdown("</div>", unsafe_allow_html=True)

    # -------- JOB MATCHING --------
    st.markdown("## 💼 Job Role Matching")

    best_job, best_score = None, 0

    for job, skills in job_roles.items():
        matched = extract_skills(resume_text, skills)
        score = calculate_score(matched, len(skills))

        if score > best_score:
            best_job, best_score = job, score

        if score > 0:
            st.markdown("<div class='card'>", unsafe_allow_html=True)
            st.markdown(f"### {job}")
            st.progress(score)
            st.markdown(f"Match Score: **{score}%**")
            st.markdown(f"Matched Skills: {', '.join(matched)}")
            st.markdown("</div>", unsafe_allow_html=True)

    # -------- BEST ROLE --------
    if best_job:
        st.success(f"🎯 Best Suited Role: **{best_job}** ({best_score}% match)")

    # -------- SKILL GAP --------
    st.markdown("## 🛠 Skill Gap Analysis")

    for job, skills in job_roles.items():
        matched = extract_skills(resume_text, skills)
        missing = list(set(skills) - set(matched))

        if matched:
            with st.expander(f"{job} – Missing Skills"):
                if missing:
                    st.write(", ".join(missing))
                else:
                    st.success("Perfect match 🎉")

    # -------- LEARNING --------
    st.markdown("## 📚 Personalized Learning Paths")

    resource_map = {
        "python": "Python – Coursera / Udemy",
        "machine learning": "Machine Learning – Andrew Ng",
        "java": "Java Masterclass",
        "sql": "SQL for Data Analysis",
        "react": "React Official Docs",
        "deep learning": "Deep Learning Specialization"
    }

    missing_skills = all_skills - set(found_skills)
    resources = {resource_map[s] for s in missing_skills if s in resource_map}

    if resources:
        for r in resources:
            st.info(r)
    else:
        st.success("No learning gaps detected 🚀")

    # -------- RESUME TIPS --------
    st.markdown("## ✍ Resume Improvement Tips")

    tips = []

    if len(found_skills) < 5:
        tips.append("Add a detailed technical skills section")

    if "project" not in resume_text:
        tips.append("Mention academic or personal projects")

    if "internship" not in resume_text:
        tips.append("Include internships or hands-on experience")

    if tips:
        for tip in tips:
            st.warning(tip)
    else:
        st.success("Your resume looks strong 👍")

    # -------- SCORE --------
    st.markdown("## 📊 Resume Strength Score")
    resume_score = min(100, len(found_skills) * 10)
    st.progress(resume_score)
    st.markdown(f"<h3 style='text-align:center;'>Score: {resume_score}/100</h3>",
                unsafe_allow_html=True)

    st.markdown("---")
    st.markdown(
        "<p style='text-align:center; color:gray;'>Built with ❤️ using Python & Streamlit</p>",
        unsafe_allow_html=True
    )
