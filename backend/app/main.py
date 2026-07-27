from fastapi import FastAPI, UploadFile, File, Form, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from pathlib import Path
import shutil
import uuid

from . import pdfreader
from .resume_scorer import calculate_resume_score


app = FastAPI(title="ResumeMatch AI API")


app.add_middleware(
    CORSMiddleware,
    allow_origins=["https://resume-reviewer-azure-eight.vercel.app/"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)


BASE_DIR = Path(__file__).resolve().parent
PROJECT_DIR = BASE_DIR.parent
UPLOAD_DIR = PROJECT_DIR / "uploads"
FRONTEND_DIR = PROJECT_DIR / "frontend"
UPLOAD_DIR.mkdir(parents=True, exist_ok=True)


def _is_pdf_upload(resume: UploadFile) -> bool:
    """Accept PDFs even when the browser sends a generic content type."""
    if resume.content_type == "application/pdf":
        return True
    if resume.filename and resume.filename.lower().endswith(".pdf"):
        return True
    return False


@app.get("/")
def root():
    """Serve the web UI when opened through the backend."""
    index_html = FRONTEND_DIR / "index.html"
    if index_html.is_file():
        return FileResponse(index_html, media_type="text/html")
    return {"message": "ResumeMatch AI API is running. Place index.html in frontend/."}


@app.get("/api/health")
def health():
    return {"status": "ok", "message": "ResumeMatch AI API is running"}


@app.post("/api/evaluate")
async def evaluate_resume(
    resume: UploadFile = File(...),
    job_description: str = Form(...)
):
    if not _is_pdf_upload(resume):
        raise HTTPException(
            status_code=400,
            detail="Only PDF resumes are supported."
        )

    if not job_description.strip():
        raise HTTPException(
            status_code=400,
            detail="Job description is required."
        )

    temp_path = UPLOAD_DIR / f"{uuid.uuid4()}.pdf"

    try:
        with temp_path.open("wb") as buffer:
            shutil.copyfileobj(resume.file, buffer)

        resume_sections = pdfreader.extract_resume_sections(
            str(temp_path),
            as_dict=True
        )

        resume_text = "\n\n".join(
            content
            for content in resume_sections.values()
            if content
        )

        if not resume_text.strip():
            raise HTTPException(
                status_code=422,
                detail="Could not extract resume content from the PDF."
            )

        experience_text = resume_sections.get(
            "experience",
            ""
        )

        result = calculate_resume_score(
            resume_text=resume_text,
            experience_text=experience_text,
            job_description=job_description
        )

        return result

    except HTTPException:
        raise

    except Exception as error:
        print(f"Evaluation error: {error}")

        raise HTTPException(
            status_code=500,
            detail=f"Resume evaluation failed: {str(error)}"
        )

    finally:
        if temp_path.exists():
            temp_path.unlink()