import pdfplumber
import re


def extract_resume_text(pdf_path):
    """Extract complete text from PDF."""

    text = ""

    with pdfplumber.open(pdf_path) as pdf:
        for page in pdf.pages:
            page_text = page.extract_text()

            if page_text:
                text += page_text + "\n"

    return text.strip()


def extract_resume_sections(pdf_path, as_dict: bool = False):
    """Extract only Experience, Skills, Projects, and Education sections.

    Parameters
    ----------
    pdf_path : str
        Path to the resume PDF.
    as_dict : bool, default False
        If True, return the {section_name: content} dictionary instead of
        a single joined string. Most callers (e.g. MyMachine.py) want the
        joined string, since it gets combined with the job description and
        fed straight into the vectorizer.

    Returns
    -------
    str or dict
    """

    # Step 1: Extract full resume text
    text = extract_resume_text(pdf_path)

    # Step 2: Define possible section headings
    section_patterns = {
        "experience": [
            "experience",
            "work experience",
            "professional experience",
            "employment history"
        ],

        "skills": [
            "skills",
            "technical skills",
            "core competencies",
            "technologies"
        ],

        "projects": [
            "projects",
            "personal projects",
            "academic projects",
            "project experience"
        ],

        "education": [
            "education",
            "academic background",
            "academic qualifications",
            "educational qualifications"
        ]
    }

    # Step 3: Create a combined list of all possible headings
    all_headings = []

    for headings in section_patterns.values():
        all_headings.extend(headings)

    # Sort longest first to prevent "experience"
    # from matching before "work experience"
    all_headings.sort(key=len, reverse=True)

    # Escape headings for safe regex use
    heading_pattern = "|".join(
        re.escape(heading) for heading in all_headings
    )

    # Step 4: Find all section headings
    pattern = re.compile(
        rf"(?im)^\s*({heading_pattern})\s*:?\s*$"
    )

    matches = list(pattern.finditer(text))

    # Step 5: Prepare result dictionary
    sections = {
        "experience": "",
        "skills": "",
        "projects": "",
        "education": ""
    }

    # Step 6: Extract content between headings
    for i, match in enumerate(matches):

        heading = match.group(1).lower().strip()

        # Find which standard section this heading belongs to
        section_name = None

        for key, possible_headings in section_patterns.items():
            if heading in possible_headings:
                section_name = key
                break

        # Ignore sections that we don't need
        if section_name is None:
            continue

        # Content starts after current heading
        start = match.end()

        # Content ends at next detected heading
        if i + 1 < len(matches):
            end = matches[i + 1].start()
        else:
            end = len(text)

        section_content = text[start:end].strip()

        sections[section_name] = section_content

    if as_dict:
        return sections

    # BUG FIX: the original code did `resume_text = []` followed by
    # `resume_text += section_content`, where section_content is a str.
    # `list += str` extends the list one CHARACTER at a time instead of
    # appending the string, so the function silently returned something
    # like ['P', 'r', 'o', 'g', ...] instead of "Programming ...".
    # That corrupted list then got stringified (str(list)) wherever it was
    # used downstream (e.g. inside an f-string in MyMachine.py), so the
    # model was scoring resumes on garbage text.
    #
    # Fix: build a plain string, joining only the non-empty sections with
    # a blank line so section boundaries aren't lost.
    parts = [content for content in sections.values() if content]
    return "\n\n".join(parts)


# Usage
'''resume_sections = extract_resume_sections(pdf_path, as_dict=True)

print("\n========== EXPERIENCE ==========")
print(resume_sections["experience"])

print("\n========== SKILLS ==========")
print(resume_sections["skills"])

print("\n========== PROJECTS ==========")
print(resume_sections["projects"])

print("\n========== EDUCATION ==========")
print(resume_sections["education"])'''
