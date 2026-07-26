def recommend_job(skills):

    skills = [skill.lower() for skill in skills]

    if "python" in skills and "machine learning" in skills:
        return "Machine Learning Engineer"

    elif "python" in skills and "flask" in skills:
        return "Python Flask Developer"

    elif "html" in skills and "css" in skills and "javascript" in skills:
        return "Frontend Developer"

    elif "sql" in skills and "python" in skills:
        return "Data Analyst"

    elif "tensorflow" in skills or "keras" in skills:
        return "AI Engineer"

    elif "git" in skills and "github" in skills:
        return "Software Developer"

    else:
        return "General Software Engineer"