# AI-Resume-Career-Intelligence-Dashboard



# 🚀 AI Resume & Career Intelligence Dashboard

An **interactive multi-page Streamlit application** that analyzes resumes, recommends job roles, generates career roadmaps, evaluates skill match, fetches live job opportunities, and simulates ATS (Applicant Tracking System) scores.

This tool is designed for students, job seekers, and professionals to **assess their skills**, **discover job opportunities**, and **plan their career roadmap** efficiently.

---

## 🛠 Features

### 1. Resume Analysis

* Upload PDF resumes and preview the content.
* Clean and tokenize resume text for analysis.

### 2. Role Recommendation & Skill Match

* Suggests best-fit roles based on extracted skills.
* Displays skill match percentage with a progress bar.
* Highlights matched and missing skills.

### 3. Career Roadmap

* Provides beginner → intermediate → advanced roadmap for each role.
* Covers 10+ job roles including Data Scientist, ML Engineer, Web Developer, Cloud Engineer, etc.
* Guides skill development based on your current resume.

### 4. Job Opportunities

* Fetches **top 10 live jobs per role** using the **ArbeitNow free job API**.
* Stores jobs in **SQLite database** to reduce API calls and improve performance.
* Shows job title, company, location, and apply link.

### 5. Skill Breakdown & ATS Simulation

* Visualizes skill coverage with progress bars.
* Simulates ATS score based on resume match for the selected role.
* Displays insights on skill gaps and improvement areas.

---

## 🗂 Pages Overview

| Page       | Features                                              |
| ---------- | ----------------------------------------------------- |
| **Page 1** | Upload Resume, Resume Preview                         |
| **Page 2** | Best-Fit Job Roles, Skill Match, Job Opportunities    |
| **Page 3** | Skill Breakdown, Career Roadmap, ATS Score Simulation |

---

## 📦 Technologies Used

* **Python 3.x**
* **Streamlit** – Interactive web UI
* **PyPDF2** – PDF resume parsing
* **NLTK** – Tokenization & stopword removal
* **SentenceTransformers** – Semantic similarity & role matching
* **Scikit-learn** – Cosine similarity
* **Plotly** – Pie charts for skill match visualization
* **SQLite** – Local database caching for job postings
* **Requests** – Fetching live job postings

---

## ⚡ Installation

1. Clone the repository:

```bash
git clone https://github.com/yourusername/ai-career-dashboard.git
cd ai-career-dashboard
```

2. Create a virtual environment (optional but recommended):

```bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate     # Windows
```

3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Run the app:

```bash
streamlit run app.py
```

---

## 🧰 How It Works

1. **Upload Resume**: Upload your PDF resume.
2. **Role Matching**: System extracts skills and recommends top roles.
3. **Skill Analysis**: Compare resume skills with required role skills.
4. **Job Opportunities**: Fetches jobs from the free job API and caches them locally.
5. **Career Roadmap**: Guides skill acquisition from beginner → advanced.
6. **ATS Simulation**: Calculates a simulated ATS score based on role matching.

---

## 🗃 Database

* Jobs are cached in `jobs_cache.db`.
* Each role stores:

  * `role`: Job role
  * `jobs`: JSON of top job postings
  * `last_updated`: Timestamp to refresh jobs daily

---

## ⚙️ Customization

* Add more **job roles** and their skills in `JOB_ROLES`.
* Expand **career roadmap** in `CAREER_ROADMAP`.
* Switch to other **free job APIs** in the `fetch_jobs_db` function.

---

## 🔮 Future Enhancements

* Add **multiple free job APIs** for hybrid job search.
* Implement **RAG-based semantic job matching**.
* Interactive **skill-gap heatmaps**.
* Personalized **course recommendations** based on missing skills.
* Voice-assisted resume evaluation.


