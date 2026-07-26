def generate_feedback(skills, ats_score):

    feedback = []

    if ats_score >= 80:
        feedback.append("Excellent resume. Your profile matches many required skills.")

    elif ats_score >= 60:
        feedback.append("Good resume. Add a few more relevant technical skills to improve your ATS score.")

    else:
        feedback.append("Your resume needs improvement.")
        feedback.append("Include more technical skills relevant to the job.")

    if "Python" not in skills:
        feedback.append("Add Python to your skill set if applicable.")

    if "SQL" not in skills:
        feedback.append("Mention SQL if you have experience with databases.")

    if "Git" not in skills:
        feedback.append("Include Git or GitHub experience.")

    if "Machine Learning" not in skills:
        feedback.append("Add Machine Learning projects if you have any.")

    return feedback