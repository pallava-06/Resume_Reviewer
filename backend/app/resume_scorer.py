from pathlib import Path

# Works whether this module is imported as part of the `app` package
# (e.g. via `uvicorn app.main:app`) or run directly as a standalone
# script (e.g. `python resume_scorer.py` for the __main__ test block).
try:
    from . import pdfreader
    from .semantic_matcher import calculate_semantic_similarity
    from .skill_matcher import calculate_skill_match
    from .experience_matcher import calculate_experience_match
except ImportError:
    import pdfreader
    from semantic_matcher import calculate_semantic_similarity
    from skill_matcher import calculate_skill_match
    from experience_matcher import calculate_experience_match


# ---------------------------------------------------------
# Project paths
# ---------------------------------------------------------

BASE_DIR = Path(__file__).resolve().parent
DATASET_DIR = BASE_DIR.parent / "dataset"


# ---------------------------------------------------------
# Convert final score into a readable verdict
# ---------------------------------------------------------

def get_verdict(final_score):
    """
    Convert numerical final score into a human-readable verdict.
    """

    if final_score >= 80:
        return "Strong Match"

    elif final_score >= 65:
        return "Good Match"

    elif final_score >= 50:
        return "Moderate Match"

    else:
        return "Low Match"


# ---------------------------------------------------------
# Calculate complete resume score
# ---------------------------------------------------------

def calculate_resume_score(
    resume_text,
    experience_text,
    job_description
):
    """
    Calculate complete resume-to-job match score.

    Components:
        1. Semantic similarity
        2. Skill matching
        3. Experience matching

    Returns
    -------
    dict
        Complete scoring result.
    """

    # -----------------------------------------------------
    # 1. Semantic similarity
    # -----------------------------------------------------

    semantic_raw = calculate_semantic_similarity(
        resume_text,
        job_description
    )

    semantic_score = round(
        max(0.0, min(semantic_raw * 100, 100.0)),
        2
    )


    # -----------------------------------------------------
    # 2. Skill matching
    # -----------------------------------------------------

    skill_result = calculate_skill_match(
        resume_text,
        job_description
    )

    skill_score = skill_result["skill_score"]


    # -----------------------------------------------------
    # 3. Experience matching
    # -----------------------------------------------------

    experience_result = calculate_experience_match(
        experience_text,
        job_description
    )

    experience_score = experience_result["experience_score"]
    required_experience = experience_result["required_experience"]


    # -----------------------------------------------------
    # 4. Final weighted score
    # -----------------------------------------------------

    if required_experience is None:

        # No experience requirement found in JD.
        # Redistribute experience weight between semantic
        # similarity and skill matching.

        semantic_weight = 0.65
        skill_weight = 0.35

        final_score = (
            semantic_score * semantic_weight
            +
            skill_score * skill_weight
        )

    else:

        semantic_weight = 0.60
        skill_weight = 0.30
        experience_weight = 0.10

        final_score = (
            semantic_score * semantic_weight
            +
            skill_score * skill_weight
            +
            experience_score * experience_weight
        )

    final_score = round(final_score, 2)


    # -----------------------------------------------------
    # 5. Generate verdict
    # -----------------------------------------------------

    verdict = get_verdict(final_score)


    # -----------------------------------------------------
    # 6. Return complete result
    # -----------------------------------------------------

    return {
        "semantic_score": semantic_score,

        "skill_score": skill_score,

        "candidate_experience":
            experience_result["candidate_experience"],

        "required_experience":
            required_experience,

        "experience_score":
            experience_score,

        "resume_skills":
            skill_result["resume_skills"],

        "required_skills":
            skill_result["required_skills"],

        "matched_skills":
            skill_result["matched_skills"],

        "missing_skills":
            skill_result["missing_skills"],

        "final_score":
            final_score,

        "verdict":
            verdict
    }


# ---------------------------------------------------------
# Test complete system with actual resume PDF
# ---------------------------------------------------------

if __name__ == "__main__":

    # Resume PDF path
    resume_path = (
        DATASET_DIR /
        "sample_ai_ml_developer_resume.pdf"
    )

    # Extract relevant sections from resume
    resume_sections = pdfreader.extract_resume_sections(
        str(resume_path),
        as_dict=True
    )

    resume_text = "\n\n".join(
        content
        for content in resume_sections.values()
        if content
    )

    experience_text = resume_sections["experience"]

    # Example job description
    job_description = """
    We are looking for an AI and Machine Learning Developer
    with at least 2 years of professional experience.

    The candidate should have strong skills in Python,
    machine learning, deep learning, TensorFlow, PyTorch,
    scikit-learn, NLP, computer vision, OpenCV, SQL,
    Docker and AWS.

    Experience building classification models,
    preprocessing data, feature engineering,
    model evaluation and REST APIs is preferred.
    """

    # Temporary candidate experience value.
    # Later we will extract this automatically.
    candidate_experience = 2.0

    # Calculate complete score
    result = calculate_resume_score(
        resume_text=resume_text,
        experience_text=experience_text,
        job_description=job_description
    )

    # -----------------------------------------------------
    # Display results
    # -----------------------------------------------------

    print("\n" + "=" * 50)
    print("       SMART RESUME SCREENING RESULT")
    print("=" * 50)

    print(
        "\nSemantic Similarity:",
        result["semantic_score"],
        "%"
    )

    print(
        "Skill Match:",
        result["skill_score"],
        "%"
    )

    print(
        "Experience Match:",
        result["experience_score"],
        "%"
    )

    print(
        "\nCandidate Experience:",
        result["candidate_experience"],
        "years"
    )

    print(
        "Required Experience:",
        result["required_experience"],
        "years"
    )

    print("\nMatched Skills:")
    for skill in result["matched_skills"]:
        print("  ✓", skill)

    print("\nMissing Skills:")
    for skill in result["missing_skills"]:
        print("  ✗", skill)

    print("\n" + "-" * 50)

    print(
        "FINAL SCORE:",
        result["final_score"],
        "%"
    )

    print(
        "VERDICT:",
        result["verdict"]
    )

    print("-" * 50)