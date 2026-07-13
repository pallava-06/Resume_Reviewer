# 🚀 ResumeMatch AI

> **Know your fit before you apply.**

ResumeMatch AI is an AI-powered resume screening and job-matching application that analyzes how well a candidate's resume aligns with a specific job description.

Instead of relying only on basic keyword matching, ResumeMatch AI combines **semantic similarity, technical skill matching, and experience analysis** to generate an explainable match score, identify matched and missing skills, and provide a clear compatibility verdict.

---

## ✨ Features

- 📄 Upload and analyze PDF resumes
- 💼 Compare a resume against any job description
- 🧠 Semantic similarity analysis using Sentence Transformers
- 🎯 Automatic technical skill extraction and matching
- 🔍 Identification of matched and missing skills
- 📊 Automatic candidate experience calculation
- 💼 Comparison against required job experience
- ⚡ Weighted resume-to-job match score
- 🏷️ Human-readable compatibility verdict
- 🎨 Modern and responsive web interface
- 🔄 TF-IDF fallback for low-memory environments

---

## 🎥 How It Works

The application follows a simple three-step workflow:

### 1️⃣ Upload Your Resume

Upload a text-based resume in PDF format. The application extracts relevant professional information, including:

- Experience
- Technical Skills
- Projects
- Education

### 2️⃣ Paste the Job Description

Enter the complete description of the job you're targeting.

The system automatically analyzes:

- Required technical skills
- Experience requirements
- Overall semantic relevance

### 3️⃣ Get Your Match Report

ResumeMatch AI generates a detailed report containing:

- Final Match Score
- Semantic Similarity Score
- Skill Match Score
- Experience Match Score
- Matched Skills
- Missing Skills
- Candidate Experience
- Required Experience
- Overall Match Verdict

---

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| 🐍 **Python** | Core application and scoring logic |
| ⚡ **FastAPI** | Backend API development |
| 🤗 **Sentence Transformers** | Semantic text embeddings |
| 🧠 **all-MiniLM-L6-v2** | Pre-trained NLP embedding model |
| 📐 **Cosine Similarity** | Semantic relevance measurement |
| 📊 **Scikit-learn** | Similarity calculation and TF-IDF fallback |
| 📄 **PDFPlumber** | Resume PDF text extraction |
| 🔤 **Regular Expressions** | Skill, section, and experience extraction |
| 🎨 **HTML5** | Frontend structure |
| 💅 **CSS3** | Responsive UI design and animations |
| ⚙️ **JavaScript** | Frontend logic and API integration |

---

## 🧠 How the AI Matching System Works

ResumeMatch AI evaluates a resume using three major components:

### 1. Semantic Similarity — 60%

The system uses the pre-trained:

**`sentence-transformers/all-MiniLM-L6-v2`**

model to convert the resume and job description into numerical vector embeddings.

Cosine similarity is then calculated between these embeddings to determine how closely the overall meaning of the resume aligns with the job description.

If the embedding model is unavailable, the application automatically falls back to **TF-IDF with cosine similarity**.

---

### 2. Skill Matching — 30%

The application extracts known technical skills from both:

- The candidate's resume
- The target job description

It then determines:

- ✅ Matched Skills
- ❌ Missing Skills
- 📊 Skill Match Percentage

The skill score is calculated as:

**Skill Match Score = Matched Required Skills / Total Required Skills × 100**

---

### 3. Experience Matching — 10%

The system automatically:

1. Extracts employment date ranges from the resume.
2. Calculates the candidate's total unique professional experience.
3. Detects the minimum experience required by the job description.
4. Compares candidate experience against the requirement.

Overlapping employment periods are merged to prevent experience from being counted twice.

---

## 📊 Final Score Calculation

When the job description contains an experience requirement:

```text
Final Score =
(Semantic Similarity × 60%)
+ (Skill Match × 30%)
+ (Experience Match × 10%)
