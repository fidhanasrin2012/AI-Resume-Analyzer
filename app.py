

from flask import Flask, render_template, request
import os

from resume_parser import extract_text
from skill_matcher import analyze_skills
from resume_feedback import generate_feedback
from job_matcher import calculate_match
from report_generator import generate_report
from job_recommender import recommend_job
from database import create_database, save_resume, get_all_resumes

app = Flask(__name__)

# Create database
create_database()

# Upload folder
UPLOAD_FOLDER = "uploads"
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)


# ---------------- HOME PAGE ---------------- #

@app.route("/")
def home():
    return render_template("index.html")


# ---------------- UPLOAD RESUME ---------------- #

@app.route("/upload", methods=["POST"])
def upload():

    if "resume" not in request.files:
        return "No file uploaded"

    file = request.files["resume"]

    if file.filename == "":
        return "No file selected"

    # Save uploaded resume
    filepath = os.path.join(app.config["UPLOAD_FOLDER"], file.filename)
    file.save(filepath)

    # Extract text
    resume_text = extract_text(filepath)

    # Get Job Description
    job_description = request.form.get("job_description", "")

    # Job Match Percentage
    match_percentage = calculate_match(
        resume_text,
        job_description
    )

    # Skill Analysis
    skills, missing_skills, ats_score = analyze_skills(resume_text)

    # Resume Rating
    if ats_score >= 90:
        rating = "Excellent ⭐⭐⭐⭐⭐"
    elif ats_score >= 75:
        rating = "Very Good ⭐⭐⭐⭐"
    elif ats_score >= 60:
        rating = "Good ⭐⭐⭐"
    elif ats_score >= 40:
        rating = "Average ⭐⭐"
    else:
        rating = "Needs Improvement ⭐"

    # Feedback
    feedback = generate_feedback(skills, ats_score)

    generate_report(
        file.filename,
        ats_score,
        match_percentage,
        skills,
        feedback
    ) 

    # Recommended Job
    recommended_job = recommend_job(skills)

    # Save in Database
    save_resume(
        file.filename,
        ats_score,
        match_percentage,
        skills
    )

    

    # Display Result
    return render_template(
        "result.html",
        resume_text=resume_text,
        skills=skills,
        missingskills=missing_skills,
        ats_score=ats_score,
        rating=rating,
        feedback=feedback,
        match_percentage=match_percentage,
        recommended_job=recommended_job
    )

# ---------------- DASHBOARD ---------------- #

@app.route("/dashboard")
def dashboard():

    resumes = get_all_resumes()

    total_candidates = len(resumes)

    average_score = 0

    if total_candidates > 0:
        average_score = sum(resume[2] for resume in resumes) / total_candidates

    return render_template(
        "dashboard.html",
        resumes=resumes,
        total_candidates=total_candidates,
        average_score=round(average_score, 2)
    )


# ---------------- SEARCH ---------------- #

@app.route("/search")
def search():

    skill = request.args.get("skill", "")

    resumes = get_all_resumes()

    filtered = []

    for resume in resumes:
        if skill.lower() in resume[4].lower():
            filtered.append(resume)

    total_candidates = len(filtered)

    average_score = 0

    if total_candidates > 0:
        average_score = sum(resume[2] for resume in filtered) / total_candidates

    return render_template(
        "dashboard.html",
        resumes=filtered,
        total_candidates=total_candidates,
        average_score=round(average_score, 2)
    )


# ---------------- RUN APP ---------------- #

if __name__ == "__main__":
    app.run(debug=True)