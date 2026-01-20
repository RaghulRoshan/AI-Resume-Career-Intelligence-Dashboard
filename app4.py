# ============================================================
# AI Resume & Career Intelligence Dashboard (Multi-Page + DB)
# ============================================================

import streamlit as st
import PyPDF2
import nltk
import requests
import sqlite3
from datetime import datetime, timedelta
from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity
import plotly.graph_objects as go
import json

# ------------------------------------------------------------
# INITIAL SETUP
# ------------------------------------------------------------
nltk.download("punkt", quiet=True)
nltk.download("stopwords", quiet=True)

st.set_page_config(page_title="AI Career Dashboard", layout="wide")
st.title("🚀 AI Resume & Career Intelligence Dashboard")

# ------------------------------------------------------------
# DATABASE SETUP (SQLite)
# ------------------------------------------------------------
conn = sqlite3.connect("jobs_cache.db", check_same_thread=False)
cursor = conn.cursor()

# Create table to store jobs by role
cursor.execute("""
CREATE TABLE IF NOT EXISTS jobs_cache (
    role TEXT PRIMARY KEY,
    jobs TEXT,
    last_updated TEXT
)
""")
conn.commit()

# ------------------------------------------------------------
# LOAD MODEL
# ------------------------------------------------------------
@st.cache_resource
def load_model():
    return SentenceTransformer("all-MiniLM-L6-v2")

model = load_model()

# ------------------------------------------------------------
# JOB ROLES & SKILLS
# ------------------------------------------------------------
JOB_ROLES = {
    "Data Scientist": ["python","sql","machine learning","statistics","pandas","numpy"],
    "Data Analyst": ["excel","sql","python","power bi","tableau"],
    "AI Engineer": ["python","deep learning","nlp","tensorflow","pytorch"],
    "ML Engineer": ["python","scikit-learn","mlops","docker"],
    "Software Engineer": ["python","java","data structures","algorithms"],
    "Web Developer": ["html","css","javascript","react"],
    "Full Stack Developer": ["html","css","javascript","django"],
    "Cloud Engineer": ["aws","docker","kubernetes"],
    "DevOps Engineer": ["ci/cd","docker","linux"],
    "Cybersecurity Analyst": ["network","linux","security"]
}

# ------------------------------------------------------------
# CAREER ROADMAP (Expanded)
# ------------------------------------------------------------
CAREER_ROADMAP = {
    "Data Scientist": {
        "Beginner": ["Python basics", "Statistics", "SQL"],
        "Intermediate": ["Pandas", "Machine Learning", "Data Visualization"],
        "Advanced": ["Deep Learning", "Big Data", "Deployment", "AI Projects"]
    },
    "Data Analyst": {
        "Beginner": ["Excel basics", "SQL basics", "Data Cleaning"],
        "Intermediate": ["Power BI", "Tableau", "Python for Data Analysis"],
        "Advanced": ["Predictive Analytics", "Dashboards", "Reporting Automation"]
    },
    "AI Engineer": {
        "Beginner": ["Python basics", "Linear Algebra", "Probability"],
        "Intermediate": ["Deep Learning", "NLP", "TensorFlow/PyTorch"],
        "Advanced": ["AI System Deployment", "Optimization", "ML Pipelines"]
    },
    "ML Engineer": {
        "Beginner": ["Python", "scikit-learn basics", "Statistics"],
        "Intermediate": ["ML models", "MLOps", "Docker"],
        "Advanced": ["Production ML", "Model Monitoring", "Cloud ML"]
    },
    "Software Engineer": {
        "Beginner": ["Programming basics", "OOP", "Git"],
        "Intermediate": ["Data Structures", "Algorithms", "APIs"],
        "Advanced": ["System Design", "Cloud", "Scalable Applications"]
    },
    "Web Developer": {
        "Beginner": ["HTML", "CSS", "JavaScript"],
        "Intermediate": ["React", "Frontend Frameworks", "Backend Basics"],
        "Advanced": ["Performance", "Security", "Deployment"]
    },
    "Full Stack Developer": {
        "Beginner": ["HTML", "CSS", "JavaScript"],
        "Intermediate": ["Django/Flask", "React", "Database Management"],
        "Advanced": ["CI/CD", "Cloud Deployment", "Scalable Apps"]
    },
    "Cloud Engineer": {
        "Beginner": ["AWS Basics", "Docker", "Linux"],
        "Intermediate": ["Kubernetes", "Cloud Architecture", "Monitoring"],
        "Advanced": ["Multi-cloud", "Security", "Cost Optimization"]
    },
    "DevOps Engineer": {
        "Beginner": ["Linux", "Shell Scripting", "Git"],
        "Intermediate": ["CI/CD Pipelines", "Docker", "Monitoring"],
        "Advanced": ["Infrastructure as Code", "Kubernetes", "Cloud DevOps"]
    },
    "Cybersecurity Analyst": {
        "Beginner": ["Network Basics", "Linux Fundamentals", "Security Basics"],
        "Intermediate": ["Threat Analysis", "Penetration Testing", "Monitoring Tools"],
        "Advanced": ["Incident Response", "Security Audits", "Advanced Threat Hunting"]
    }
}

# ------------------------------------------------------------
# RESUME PROCESSING FUNCTIONS
# ------------------------------------------------------------
def extract_resume_text(file):
    reader = PyPDF2.PdfReader(file)
    return " ".join(page.extract_text() or "" for page in reader.pages).lower()

def clean_tokens(text):
    stop_words = set(stopwords.words("english"))
    return [t for t in word_tokenize(text) if t.isalpha() and t not in stop_words]

def recommend_roles(tokens):
    results = []
    for role, skills in JOB_ROLES.items():
        matched = set(skills).intersection(tokens)
        score = round(len(matched) / len(skills) * 100, 2)
        results.append((role, score, matched))
    results.sort(key=lambda x: x[1], reverse=True)
    return results

def resume_strength(score):
    if score >= 80: return "🔥 Excellent"
    if score >= 60: return "✅ Strong"
    if score >= 40: return "⚠️ Average"
    return "❌ Needs Improvement"

# ------------------------------------------------------------
# JOB FETCHING + DATABASE CACHING
# ------------------------------------------------------------
def fetch_jobs_db(role):
    # Check DB first
    cursor.execute("SELECT jobs, last_updated FROM jobs_cache WHERE role=?", (role,))
    row = cursor.fetchone()
    if row:
        last_updated = datetime.fromisoformat(row[1])
        # Refresh daily
        if datetime.now() - last_updated < timedelta(days=1):
            return json.loads(row[0])

    # If not cached, fetch from API
    jobs = []
    try:
        data = requests.get("https://www.arbeitnow.com/api/job-board-api", timeout=8).json().get("data", [])
        role_skills = JOB_ROLES.get(role, [])
        for job in data:
            text = (job.get("title","") + " " + job.get("description","")).lower()
            if any(skill.lower() in text for skill in role_skills):
                jobs.append({
                    "title": job.get("title","N/A"),
                    "company": job.get("company_name","N/A"),
                    "location": job.get("location","Remote"),
                    "url": job.get("url","#"),
                    "role": role
                })
            if len(jobs) >= 10: break
    except:
        pass

    # Save to DB
    cursor.execute("REPLACE INTO jobs_cache VALUES (?, ?, ?)", 
                   (role, json.dumps(jobs), datetime.now().isoformat()))
    conn.commit()

    return jobs[:10]

# ------------------------------------------------------------
# MULTI-PAGE TABS
# ------------------------------------------------------------
tabs = st.tabs(["📄 Resume Upload", "🎯 Roles & Jobs", "🧠 Skills & Roadmap"])

# ---------------- Page 1: Resume Upload ----------------
with tabs[0]:
    uploaded_file = st.file_uploader("Upload your resume (PDF)", type="pdf")
    if uploaded_file:
        resume_text = extract_resume_text(uploaded_file)
        tokens = clean_tokens(resume_text)

        st.subheader("📄 Resume Preview")
        with st.expander("Click to view full resume"):
            st.text(resume_text)

# ---------------- Page 2: Best-Fit Roles & Jobs ----------------
with tabs[1]:
    if uploaded_file:
        st.subheader("🎯 Best-Fit Job Roles")
        top_roles = recommend_roles(tokens)
        for role, score, _ in top_roles:
            st.progress(score / 100, text=f"{role} — {score}%")

        selected_role = st.selectbox("Select Role", list(JOB_ROLES.keys()))

        required = set(JOB_ROLES[selected_role])
        matched = required.intersection(tokens)
        match_pct = round(len(matched) / len(required) * 100, 2)

        st.subheader("🧠 Skill Match")
        st.progress(match_pct / 100)
        st.success(f"{match_pct}% — {resume_strength(match_pct)}")

        st.subheader("💼 Job Opportunities (Top 10)")
        jobs = fetch_jobs_db(selected_role)
        if jobs:
            for idx, job in enumerate(jobs,1):
                st.markdown(f"**{idx}. [{job['title']}]({job['url']})**")
                st.caption(f"{job['company']} • {job['location']}")
                st.divider()
        else:
            st.info("No job postings found for this role right now.")

# ---------------- Page 3: Skill Breakdown & Career Roadmap ----------------
with tabs[2]:
    if uploaded_file:
        selected_role = selected_role if 'selected_role' in locals() else list(JOB_ROLES.keys())[0]
        required = set(JOB_ROLES[selected_role])
        matched = required.intersection(tokens)
        missing = required - matched

        st.subheader("🟢 Skill Breakdown")
        for skill in required:
            st.progress(1.0 if skill in matched else 0.3, text=skill)

        st.subheader("🧭 Career Roadmap")
        roadmap = CAREER_ROADMAP.get(selected_role)
        if roadmap:
            for level, items in roadmap.items():
                with st.expander(level):
                    for item in items:
                        st.markdown(f"{'✅' if item.lower() in matched else '🔜'} {item}")

        st.subheader("🧠 ATS Score Simulation")
        ats_score = round(match_pct * 0.9, 2)  # simple simulation
        st.metric("ATS Score", f"{ats_score}%")
