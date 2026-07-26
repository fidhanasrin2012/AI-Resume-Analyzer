def analyze_skills(resume_text):

    required_skills = [
        "python",
        "java",
        "sql",
        "html",
        "css",
        "javascript",
        "flask",
        "django",
        "machine learning",
        "deep learning",
        "artificial intelligence",
        "data science",
        "pandas",
        "numpy",
        "opencv",
        "tensorflow",
        "keras",
        "git",
        "github"
    ]

    resume_text = resume_text.lower()

    found_skills = []
    missing_skills = []

    for skill in required_skills:
        if skill in resume_text:
            found_skills.append(skill.title())
        else:
            missing_skills.append(skill.title())

    ats_score = int((len(found_skills) / len(required_skills)) * 100)

    return found_skills, missing_skills, ats_score