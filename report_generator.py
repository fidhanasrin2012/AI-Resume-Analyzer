import os
from reportlab.platypus import SimpleDocTemplate, Paragraph
from reportlab.lib.styles import getSampleStyleSheet


def generate_report(filename, ats_score, match_percentage, skills, feedback):

    output_path = os.path.join("static", "Resume_Report.pdf")

    pdf = SimpleDocTemplate(output_path)

    styles = getSampleStyleSheet()

    story = []

    story.append(Paragraph("<b>AI Resume Screening Report</b>", styles["Heading1"]))
    story.append(Paragraph(f"<b>Resume:</b> {filename}", styles["BodyText"]))
    story.append(Paragraph(f"<b>ATS Score:</b> {ats_score}%", styles["BodyText"]))
    story.append(Paragraph(f"<b>Job Match:</b> {match_percentage}%", styles["BodyText"]))

    story.append(Paragraph("<b>Detected Skills</b>", styles["Heading2"]))
    story.append(Paragraph(", ".join(skills), styles["BodyText"]))

    story.append(Paragraph("<b>Feedback</b>", styles["Heading2"]))

    for item in feedback:
        story.append(Paragraph(item, styles["BodyText"]))

    pdf.build(story)