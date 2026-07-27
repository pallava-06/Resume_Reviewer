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
    "github",

    # ---------------------------------------------------------
    # EEE / Electrical & Electronics Engineering (current-trend)
    # ---------------------------------------------------------

    # Power Systems / Grid
    "power systems",
    "power system",
    "power grid",
    "electric power",
    "smart grid",
    "microgrid",
    "renewable integration",
    "grid integration",
    "grid code",

    # Power generation & energy
    "solar",
    "photovoltaic",
    "pv",
    "wind energy",
    "hydropower",
    "battery energy storage",
    "bess",
    "energy storage systems",
    "ess",

    # High Voltage (HV) & substations
    "high voltage",
    "hv",
    "substation",
    "transmission",
    "distribution",
    "switchgear",
    "transformer",
    "distribution transformer",
    "reactor",
    "capacitor bank",

    # Protection & automation
    "power system protection",
    "protection relay",
    "distance protection",
    "overcurrent protection",
    "differential protection",
    "directional protection",
    "overvoltage",
    "undervoltage",
    "fault analysis",
    "fault current",
    "load flow",
    "short circuit",
    "short-circuit",

    # Power electronics & drives (very common in EEE job posts)
    "power electronics",
    "inverter",
    "rectifier",
    "dc-dc converter",
    "dc dc converter",
    "dc-ac inverter",
    "motor drive",
    "motor drives",
    "variable frequency drive",
    "vfd",
    "motor control",

    # Embedded / IoT for energy systems (trend)
    "embedded systems",
    "iot",
    "iiot",
    "internet of things",
    "edge computing",
    "data acquisition",
    "daq",
    "sensor",
    "actuator",

    # Control & instrumentation
    "control systems",
    "pid",
    "state space",
    "control theory",
    "signal processing",
    "frequency response",
    "transfer function",
    "system identification",
    "control loop",

    # PLC / SCADA / Automation (trend)
    "plc",
    "programmable logic controller",
    "scada",
    "hmi",
    "remote terminal unit",
    "rtu",
    "industrial automation",
    "industrial control",
    "process control",

    # Communication protocols (common in SCADA/IoT)
    "profinet",
    "ethernet ip",
    "modbus",
    "modbus tcp",
    "can bus",
    "iec 61850",
    "iec61850",
    "mqtt",

    # Electronics / Hardware design
    "pcb",
    "schematic",
    "embedded c",
    "c programming",
    "verilog",
    "vhdl",
    "fpga",
    "rtl",

    # Simulation & EDA / tools (popular)
    "pvsyst",
    "pact",
    "digsilent",
    "pscad",
    "psim",
    "matlab",
    "simulink",
    "emt",
    "electromagnetic transients",
    "ltspice",
    "altium designer",
    "autocad electrical",

    # Power engineering software (often used in JDs)
    "etap",
    "digsi",
    "cymed",
    "powerfactory",
    "psse",

    # Manufacturing / Testing
    "commissioning",
    "testing",
    "fault diagnosis",
    "condition monitoring",
    "vibration analysis",
    "thermal imaging",

    # E-mobility (emerging trend)
    "ev charging",
    "ev",
    "electric vehicle",
    "charger",

    # Documentation / standards
    "iec",
    "ul",
    "iec 60255",
    "safety standards",

    # Versioning / collaboration still relevant for EEE tools
    "git",
    "github",
]


# ---------------------------------------------------------
# Extract skills from text
# ---------------------------------------------------------

def extract_skills(text):
    """Extract known technical skills from text.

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
    """Compare skills in the resume against skills required by the job description.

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
        skill_score = (len(matched_skills) / len(required_skills)) * 100

    return {
        "resume_skills": sorted(resume_skills),
        "required_skills": sorted(required_skills),
        "matched_skills": sorted(matched_skills),
        "missing_skills": sorted(missing_skills),
        "skill_score": round(skill_score, 2),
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

    result = calculate_skill_match(resume, job_description)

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

