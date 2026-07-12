# ResumeMatch AI

Upload a PDF resume and a job description to get a match score with skill, experience, and semantic breakdowns.

## Quick start

From the project root:

```powershell
.\venv\Scripts\uvicorn.exe app.main:app --reload
```

Then open **http://127.0.0.1:8000/** in your browser.

That single URL serves both the UI and the API. You do not need Live Server or a separate HTML file.

The first evaluation may take a little longer while the embedding model loads. Later requests are much faster.

## What was fixed

- **Backend serves the frontend** at `/` so everything runs from one address.
- **Clearer errors** when the backend is not running or the PDF cannot be read.
- **PDF detection** accepts files even when the browser sends a generic content type.
- **Lazy model loading** so the server starts quickly; the model loads on the first evaluation.

## Troubleshooting

| Problem | Fix |
|---------|-----|
| Red banner: "Cannot reach the backend" | Run `uvicorn app.main:app --reload` from the project root, then open http://127.0.0.1:8000/ |
| "Could not extract resume content from the PDF" | Use a text-based PDF (not a scanned image). Export from Word/Google Docs or use a PDF with selectable text. |
| Stuck on processing with no error | Hard refresh the page (`Ctrl+Shift+R`) and use http://127.0.0.1:8000/ instead of an old saved copy of `app.html`. |
| First run is slow | Normal — the ML model downloads/loads once, then stays in memory. |

## Project layout

```
app/
  main.py              FastAPI routes + serves frontend
  pdfreader.py         PDF text extraction
  resume_scorer.py     Combines all scores
  semantic_matcher.py  Embedding similarity
  skill_matcher.py     Skill keyword matching
  experience_matcher.py Experience years parsing
frontend/
  app.html             Web UI
uploads/               Temporary PDF storage (auto-cleaned)
dataset/               Sample resume for local testing
```

## API

- `GET /` — Web UI
- `GET /api/health` — Health check
- `POST /api/evaluate` — multipart form: `resume` (PDF file) + `job_description` (text)
