import re


# --------------------------------------------------
# Skill Database
# --------------------------------------------------

SKILLS = [

    # Programming Languages
    "python",
    "java",
    "javascript",
    "typescript",
    "c",
    "c++",
    "c#",
    "r",
    "php",
    "go",
    "ruby",
    "kotlin",
    "swift",

    # Web Development
    "html",
    "css",
    "react",
    "angular",
    "vue",
    "node.js",
    "node",
    "express",
    "flask",
    "django",
    "fastapi",
    "spring boot",

    # Databases
    "sql",
    "mysql",
    "postgresql",
    "mongodb",
    "oracle",
    "sqlite",
    "redis",

    # Data Science
    "machine learning",
    "deep learning",
    "data science",
    "data analysis",
    "natural language processing",
    "nlp",
    "computer vision",

    # Python Libraries
    "numpy",
    "pandas",
    "matplotlib",
    "seaborn",
    "scikit-learn",
    "tensorflow",
    "pytorch",
    "keras",

    # Cloud
    "aws",
    "azure",
    "google cloud",
    "gcp",

    # DevOps
    "docker",
    "kubernetes",
    "jenkins",
    "git",
    "github",
    "gitlab",

    # Tools
    "power bi",
    "tableau",
    "excel",
    "jira",

    # Concepts
    "rest api",
    "api",
    "oop",
    "object oriented programming",
    "data structures",
    "algorithms",
    "microservices"
]


# --------------------------------------------------
# Extract Skills
# --------------------------------------------------

def extract_skills(text):

    text = text.lower()

    found_skills = []


    for skill in SKILLS:

        # Escape skill name for regex
        escaped_skill = re.escape(skill)


        # Word boundary matching
        pattern = r"(?<!\w)" + escaped_skill + r"(?!\w)"


        if re.search(
            pattern,
            text
        ):

            found_skills.append(
                skill
            )


    return sorted(
        list(
            set(found_skills)
        )
    )


# --------------------------------------------------
# Compare Skills
# --------------------------------------------------

def compare_skills(
    resume_skills,
    job_skills
):

    resume_set = set(
        resume_skills
    )

    job_set = set(
        job_skills
    )


    # Matching skills
    matched_skills = sorted(
        resume_set.intersection(
            job_set
        )
    )


    # Missing skills
    missing_skills = sorted(
        job_set.difference(
            resume_set
        )
    )


    return (
        matched_skills,
        missing_skills
    )