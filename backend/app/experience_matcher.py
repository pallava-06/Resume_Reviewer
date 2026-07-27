import re
from datetime import datetime


# ---------------------------------------------------------
# Month names
# ---------------------------------------------------------

MONTHS = {
    "january": 1,
    "february": 2,
    "march": 3,
    "april": 4,
    "may": 5,
    "june": 6,
    "july": 7,
    "august": 8,
    "september": 9,
    "october": 10,
    "november": 11,
    "december": 12,

    # Short month names
    "jan": 1,
    "feb": 2,
    "mar": 3,
    "apr": 4,
    "jun": 6,
    "jul": 7,
    "aug": 8,
    "sep": 9,
    "sept": 9,
    "oct": 10,
    "nov": 11,
    "dec": 12
}


# ---------------------------------------------------------
# Extract required experience from job description
# ---------------------------------------------------------

def extract_required_experience(job_description):
    """
    Extract minimum required years of experience from a JD.

    Examples:
        3 years of experience   -> 3
        3+ years of experience  -> 3
        minimum 2 years         -> 2
        at least 4 years        -> 4
        2-5 years of experience -> 2
    """

    if not job_description:
        return None

    text = job_description.lower()

    patterns = [
        # 2-5 years or 2 to 5 years
        r"(\d+(?:\.\d+)?)\s*(?:-|–|—|to)\s*\d+(?:\.\d+)?\s*years?",

        # minimum 3 years
        r"(?:minimum|min\.?)\s*(?:of\s*)?(\d+(?:\.\d+)?)\s*years?",

        # at least 3 years
        r"at\s+least\s+(\d+(?:\.\d+)?)\s*years?",

        # 3+ years
        r"(\d+(?:\.\d+)?)\s*\+\s*years?",

        # 3 years of experience
        r"(\d+(?:\.\d+)?)\s*years?\s+(?:of\s+)?experience",
    ]

    for pattern in patterns:
        match = re.search(pattern, text)

        if match:
            return float(match.group(1))

    return None


# ---------------------------------------------------------
# Convert month and year to a numerical month index
# ---------------------------------------------------------

def month_to_index(month_name, year):
    """
    Convert a date into an integer month index.

    Example:
        January 2024 -> 2024 * 12 + 1
    """

    month_number = MONTHS[month_name.lower()]
    return int(year) * 12 + month_number


# ---------------------------------------------------------
# Extract employment date ranges
# ---------------------------------------------------------

def extract_employment_periods(experience_text):
    """
    Extract employment date ranges from the resume's
    professional-experience section.

    Examples:
        January 2024 - June 2024
        Jul 2024 – Present
        March 2022 to December 2023

    Returns:
        List of (start_month_index, end_month_index) tuples.
    """

    if not experience_text:
        return []

    current_date = datetime.now()

    month_pattern = "|".join(
        sorted(MONTHS.keys(), key=len, reverse=True)
    )

    pattern = re.compile(
        rf"\b({month_pattern})\.?\s+(\d{{4}})"
        rf"\s*(?:-|–|—|to)\s*"
        rf"(?:(present|current|now)|"
        rf"({month_pattern})\.?\s+(\d{{4}}))\b",
        re.IGNORECASE
    )

    periods = []

    for match in pattern.finditer(experience_text):

        start_month = match.group(1)
        start_year = match.group(2)

        ongoing = match.group(3)

        end_month = match.group(4)
        end_year = match.group(5)

        start_index = month_to_index(
            start_month,
            start_year
        )

        if ongoing:
            end_index = (
                current_date.year * 12
                + current_date.month
            )

        else:
            end_index = month_to_index(
                end_month,
                end_year
            )

        # Ignore invalid reversed dates
        if end_index >= start_index:
            periods.append(
                (start_index, end_index)
            )

    return periods


# ---------------------------------------------------------
# Merge overlapping employment periods
# ---------------------------------------------------------

def merge_periods(periods):
    """
    Merge overlapping employment date ranges to avoid
    double-counting simultaneous jobs or internships.

    Example:

        Job A: Jan 2024 - Dec 2024
        Job B: Jun 2024 - Mar 2025

    These periods overlap, so the overlapping months should
    not be counted twice.
    """

    if not periods:
        return []

    periods = sorted(periods)

    merged = [list(periods[0])]

    for start, end in periods[1:]:

        last_start, last_end = merged[-1]

        if start <= last_end + 1:
            merged[-1][1] = max(last_end, end)

        else:
            merged.append([start, end])

    return [
        (start, end)
        for start, end in merged
    ]


# ---------------------------------------------------------
# Calculate total candidate experience
# ---------------------------------------------------------

def calculate_candidate_experience(experience_text):
    """
    Calculate total unique professional experience in years.

    Returns:
        float or None
    """

    periods = extract_employment_periods(
        experience_text
    )

    if not periods:
        return None

    merged_periods = merge_periods(periods)

    total_months = 0

    for start, end in merged_periods:
        total_months += end - start + 1

    total_years = total_months / 12

    return round(total_years, 2)


# ---------------------------------------------------------
# Calculate experience-match score
# ---------------------------------------------------------

def calculate_experience_score(
    candidate_experience,
    required_experience
):
    """
    Compare candidate experience against JD requirement.
    """

    if required_experience is None:
        return None

    if required_experience <= 0:
        return 100.0

    if candidate_experience is None:
        return 0.0

    score = (
        candidate_experience
        / required_experience
    ) * 100

    return round(
        min(score, 100.0),
        2
    )


# ---------------------------------------------------------
# Complete experience matching
# ---------------------------------------------------------

def calculate_experience_match(
    experience_text,
    job_description
):
    """
    Automatically calculate candidate experience from the
    resume and compare it against the JD requirement.
    """

    candidate_experience = (
        calculate_candidate_experience(
            experience_text
        )
    )

    required_experience = (
        extract_required_experience(
            job_description
        )
    )

    experience_score = (
        calculate_experience_score(
            candidate_experience,
            required_experience
        )
    )

    return {
        "candidate_experience":
            candidate_experience,

        "required_experience":
            required_experience,

        "experience_score":
            experience_score
    }


# ---------------------------------------------------------
# Test
# ---------------------------------------------------------

if __name__ == "__main__":

    experience_text = """
    Junior Machine Learning Developer
    July 2024 – Present

    AI/ML Intern
    January 2024 – June 2024
    """

    job_description = """
    We are looking for a Machine Learning Engineer
    with at least 2 years of professional experience.
    """

    result = calculate_experience_match(
        experience_text,
        job_description
    )

    print("\n========== EXPERIENCE RESULT ==========")

    print(
        "Candidate experience:",
        result["candidate_experience"],
        "years"
    )

    print(
        "Required experience:",
        result["required_experience"],
        "years"
    )

    print(
        "Experience score:",
        result["experience_score"],
        "%"
    )