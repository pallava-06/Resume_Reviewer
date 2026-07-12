import re


# ---------------------------------------------------------
# Known technical skills
# ---------------------------------------------------------

SKILL_DATABASE = [
    # Programming languages
    "python",
    "java",
    "javascript",
    "typescript",
    "c++",
    "c#",
    "sql",
    "r",

    # Machine Learning
    "machine learning",
    "deep learning",
    "scikit-learn",
    "xgboost",
    "random forest",
    "svm",
    "knn",
    "regression",
    "classification",
    "clustering",

    # Deep Learning frameworks
    "tensorflow",
    "keras",
    "pytorch",

    # NLP
    "nlp",
    "natural language processing",
    "nltk",
    "spacy",
    "tf-idf",
    "transformers",
    "hugging face",

    # Computer Vision
    "computer vision",
    "opencv",
    "object detection",
    "image classification",
    "face detection",

    # Data science
    "pandas",
    "numpy",
    "matplotlib",

    # Backend / APIs
    "flask",
    "fastapi",
    "rest api",

    # Cloud and DevOps
    "aws",
    "azure",
    "gcp",
    "docker",
    "kubernetes",

    # Development tools
    "git",
    "github"
]


# ---------------------------------------------------------
# Extract skills from text
# ---------------------------------------------------------

def extract_skills(text):
    """
    Extract known technical skills from text.

    Parameters
    ----------
    text : str
        Resume text or job description.

    Returns
    -------
    set
        Unique skills detected in the text.
    """

    if not text:
        return set()

    text = text.lower()

    found_skills = set()

    for skill in SKILL_DATABASE:

        pattern = r"(?<!\w)" + re.escape(skill) + r"(?!\w)"

        if re.search(pattern, text):
            found_skills.add(skill)

    return found_skills


# ---------------------------------------------------------
# Compare resume skills with required JD skills
# ---------------------------------------------------------

def calculate_skill_match(resume_text, job_description):
    """
    Compare skills in the resume against skills required
    by the job description.

    Returns
    -------
    dict
        Resume skills, required skills, matched skills,
        missing skills, and skill-match score.
    """

    resume_skills = extract_skills(resume_text)
    required_skills = extract_skills(job_description)

    matched_skills = resume_skills.intersection(required_skills)

    missing_skills = required_skills.difference(resume_skills)

    if not required_skills:
        skill_score = 0.0
    else:
        skill_score = (
            len(matched_skills) / len(required_skills)
        ) * 100

    return {
        "resume_skills": sorted(resume_skills),
        "required_skills": sorted(required_skills),
        "matched_skills": sorted(matched_skills),
        "missing_skills": sorted(missing_skills),
        "skill_score": round(skill_score, 2)
    }

if __name__ == "__main__":

    resume = """
    AI and Machine Learning Developer experienced with
    Python, SQL, TensorFlow, PyTorch, scikit-learn,
    Pandas, NumPy, NLP, OpenCV, Git and GitHub.
    """

    job_description = """
    We are looking for a Machine Learning Engineer with
    Python, TensorFlow, SQL, AWS, Docker, scikit-learn
    and NLP experience.
    """

    result = calculate_skill_match(
        resume,
        job_description
    )

    print("\n========== RESUME SKILLS ==========")
    print(result["resume_skills"])

    print("\n========== REQUIRED SKILLS ==========")
    print(result["required_skills"])

    print("\n========== MATCHED SKILLS ==========")
    print(result["matched_skills"])

    print("\n========== MISSING SKILLS ==========")
    print(result["missing_skills"])

    print("\n========== SKILL MATCH SCORE ==========")
    print(result["skill_score"], "%")