from pathlib import Path

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Works whether this module is imported as part of the `app` package
# (e.g. via `uvicorn app.main:app`) or run directly as a standalone
# script (e.g. `python semantic_matcher.py` for the __main__ test block).
try:
    from . import pdfreader
except ImportError:
    import pdfreader

BASE_DIR = Path(__file__).resolve().parent
DATASET_DIR = BASE_DIR.parent / "dataset"

_model = None
_use_embeddings = True


def _get_model():
    """Load the embedding model once, on first use."""
    global _model
    if _model is None:
        from sentence_transformers import SentenceTransformer
        _model = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")
    return _model


def _tfidf_similarity(resume_text, job_description):
    """Lightweight fallback when the embedding model cannot run."""
    vectorizer = TfidfVectorizer(stop_words="english")
    matrix = vectorizer.fit_transform([resume_text, job_description])
    return float(cosine_similarity(matrix[0:1], matrix[1:2])[0][0])


def _embedding_similarity(resume_text, job_description):
    model = _get_model()
    embeddings = model.encode([resume_text, job_description])
    return float(cosine_similarity([embeddings[0]], [embeddings[1]])[0][0])


def calculate_semantic_similarity(resume_text, job_description):
    """
    Calculate semantic similarity between a resume and job description.

    Uses sentence embeddings when available; falls back to TF-IDF on
    low-memory systems where the model cannot load.

    Returns:
        similarity_score: float between 0 and 1
    """
    global _use_embeddings

    if _use_embeddings:
        try:
            return _embedding_similarity(resume_text, job_description)
        except Exception as error:
            print(f"Embedding model unavailable, using TF-IDF fallback: {error}")
            _use_embeddings = False

    return _tfidf_similarity(resume_text, job_description)


if __name__ == "__main__":

    # Path to your sample resume
    resume_path = (
        DATASET_DIR /
        "sample_ai_ml_developer_resume.pdf"
    )

    # Extract Experience, Skills, Projects, Education
    resume_text = pdfreader.extract_resume_sections(
        str(resume_path)
    )

    # Example real job description
    job_description = """
    We are looking for an AI and Machine Learning Developer
    with strong experience in Python, machine learning,
    deep learning, TensorFlow, PyTorch, NLP, and computer vision.

    The candidate should have experience building classification
    models, preprocessing data, performing feature engineering,
    evaluating machine learning models, and deploying ML solutions.

    Knowledge of scikit-learn, Pandas, NumPy, OpenCV, Git,
    and REST APIs is preferred.
    """

    # Calculate semantic similarity
    score = calculate_semantic_similarity(
        resume_text,
        job_description
    )

    # Display results
    print("\n========== RESUME TEXT ==========\n")
    print(resume_text)

    print("\n========== JOB DESCRIPTION ==========\n")
    print(job_description)

    print("\n========== MATCH RESULT ==========\n")
    print("Raw similarity:", round(score, 4))
    print("Semantic similarity:", round(score * 100, 2), "%")