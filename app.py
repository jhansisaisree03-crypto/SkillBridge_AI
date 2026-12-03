
import os
import re
import uuid

import fitz
from docx import Document
from flask import Flask, render_template, request, send_file, abort
from werkzeug.utils import secure_filename
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from report import generate_pdf_report
from career_roles import recommend_career_roles
from interview_prep import generate_interview_questions

app = Flask(__name__)

app.config["UPLOAD_FOLDER"] = "uploads"
app.config["REPORT_FOLDER"] = "reports"
app.config["MAX_CONTENT_LENGTH"] = 5 * 1024 * 1024

os.makedirs(app.config["UPLOAD_FOLDER"], exist_ok=True)
os.makedirs(app.config["REPORT_FOLDER"], exist_ok=True)

ALLOWED_EXTENSIONS = {"pdf", "docx"}

SKILL_DATABASE = {
    "Python": ["python"],
    "Java": ["java"],
    "C++": ["c++"],
    "JavaScript": ["javascript"],
    "HTML": ["html"],
    "CSS": ["css"],
    "SQL": ["sql"],
    "MySQL": ["mysql"],
    "MongoDB": ["mongodb"],
    "Flask": ["flask"],
    "Django": ["django"],
    "React": ["react"],
    "Node.js": ["node.js", "nodejs"],
    "Machine Learning": ["machine learning", "ml"],
    "Deep Learning": ["deep learning"],
    "Natural Language Processing": ["natural language processing", "nlp"],
    "Data Analysis": ["data analysis", "data analytics"],
    "Power BI": ["power bi"],
    "Excel": ["excel", "microsoft excel"],
    "TensorFlow": ["tensorflow"],
    "PyTorch": ["pytorch"],
    "Git": ["git", "github"],
    "AWS": ["aws", "amazon web services"],
    "Azure": ["azure", "microsoft azure"],
    "Docker": ["docker"],
    "REST API": ["rest api", "restful api"]
}

LEARNING_RESOURCES = {
    "Python": ("Python Tutorial", "Python.org", "https://docs.python.org/3/tutorial/"),
    "Java": ("Java Learning", "Dev.java", "https://dev.java/learn/"),
    "C++": ("C++ Tutorial", "LearnCpp", "https://www.learncpp.com/"),
    "JavaScript": ("JavaScript Guide", "MDN", "https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide"),
    "HTML": ("HTML Learning", "MDN", "https://developer.mozilla.org/en-US/docs/Learn_web_development"),
    "CSS": ("CSS Guide", "MDN", "https://developer.mozilla.org/en-US/docs/Web/CSS"),
    "SQL": ("SQL Practice", "SQLBolt", "https://sqlbolt.com/"),
    "MySQL": ("MySQL Documentation", "MySQL", "https://dev.mysql.com/doc/"),
    "MongoDB": ("MongoDB Courses", "MongoDB University", "https://learn.mongodb.com/"),
    "Flask": ("Flask Tutorial", "Flask", "https://flask.palletsprojects.com/"),
    "Django": ("Django Tutorial", "Django", "https://docs.djangoproject.com/en/stable/intro/"),
    "React": ("React Learn", "React", "https://react.dev/learn"),
    "Node.js": ("Node.js Learning", "Node.js", "https://nodejs.org/en/learn"),
    "Machine Learning": ("ML Crash Course", "Google", "https://developers.google.com/machine-learning/crash-course"),
    "Deep Learning": ("Practical Deep Learning", "fast.ai", "https://course.fast.ai/"),
    "Natural Language Processing": ("NLP Course", "Hugging Face", "https://huggingface.co/learn/nlp-course"),
    "Data Analysis": ("Data Analysis Courses", "Kaggle", "https://www.kaggle.com/learn"),
    "Power BI": ("Power BI Training", "Microsoft Learn", "https://learn.microsoft.com/en-us/training/powerplatform/power-bi/"),
    "Excel": ("Excel Training", "Microsoft Learn", "https://learn.microsoft.com/en-us/training/excel/"),
    "TensorFlow": ("TensorFlow Tutorials", "TensorFlow", "https://www.tensorflow.org/tutorials"),
    "PyTorch": ("PyTorch Tutorials", "PyTorch", "https://pytorch.org/tutorials/"),
    "Git": ("Git Learning", "GitHub Skills", "https://skills.github.com/"),
    "AWS": ("AWS Training", "AWS Skill Builder", "https://skillbuilder.aws/"),
    "Azure": ("Azure Training", "Microsoft Learn", "https://learn.microsoft.com/en-us/training/azure/"),
    "Docker": ("Docker Getting Started", "Docker", "https://docs.docker.com/get-started/"),
    "REST API": ("HTTP and API Basics", "MDN", "https://developer.mozilla.org/en-US/docs/Web/HTTP")
}

PROJECT_IDEAS = {
    "Python": "Build a Student Management System using Python.",
    "Java": "Build a Library Management Application using Java.",
    "C++": "Build a Banking Management System using C++.",
    "JavaScript": "Build an interactive To-Do List application.",
    "HTML": "Create a personal portfolio webpage.",
    "CSS": "Design a responsive landing page.",
    "SQL": "Create and query a student database.",
    "MySQL": "Build a college database management project.",
    "MongoDB": "Create a product inventory database.",
    "Flask": "Build a Resume Upload Web App using Flask.",
    "Django": "Build a Student Portal using Django.",
    "React": "Create a dynamic dashboard using React.",
    "Node.js": "Build a REST API backend using Node.js.",
    "Machine Learning": "Build a Student Performance Prediction model.",
    "Deep Learning": "Create an Image Classification project.",
    "Natural Language Processing": "Build a Sentiment Analysis application.",
    "Data Analysis": "Create a Sales Analysis dashboard.",
    "Power BI": "Build a Business Intelligence dashboard.",
    "Excel": "Create an automated Excel reporting project.",
    "TensorFlow": "Build an Image Recognition model.",
    "PyTorch": "Create a Neural Network Classifier.",
    "Git": "Collaborate on a software project using Git.",
    "AWS": "Deploy a web application using AWS.",
    "Azure": "Deploy a cloud application using Azure.",
    "Docker": "Containerize a Flask application using Docker.",
    "REST API": "Build a simple Weather API application."
}


# Common weak phrases and stronger alternatives.
# These suggestions do not invent achievements or results.
WEAK_PHRASES = {
    "responsible for": "Managed",
    "worked on": "Developed",
    "helped with": "Supported",
    "involved in": "Contributed to",
    "good knowledge of": "Demonstrated knowledge of",
    "knowledge about": "Developed knowledge of",
    "did work on": "Contributed to",
    "made": "Created",
    "used": "Applied",
    "did": "Executed"
}

RESUME_SECTIONS = {
    "Contact Information": [
        "contact", "email", "phone", "mobile", "linkedin"
    ],
    "Career Objective / Summary": [
        "objective", "summary", "profile", "about me"
    ],
    "Education": [
        "education", "academic details", "qualification"
    ],
    "Skills": [
        "skills", "technical skills", "core competencies"
    ],
    "Projects": [
        "projects", "academic projects", "personal projects"
    ],
    "Experience / Internships": [
        "experience", "internship", "work history", "employment"
    ],
    "Certifications": [
        "certifications", "certificates", "courses"
    ]
}


def allowed_file(filename):
    return "." in filename and filename.rsplit(".", 1)[1].lower() in ALLOWED_EXTENSIONS


def extract_pdf_text(file_path):
    text = ""
    pdf = fitz.open(file_path)

    for page in pdf:
        text += page.get_text()

    pdf.close()
    return text


def extract_docx_text(file_path):
    document = Document(file_path)
    text = []

    for paragraph in document.paragraphs:
        text.append(paragraph.text)

    for table in document.tables:
        for row in table.rows:
            for cell in row.cells:
                text.append(cell.text)

    return "\n".join(text)


def extract_skills(text):
    found_skills = []
    text = text.lower()

    for skill, keywords in SKILL_DATABASE.items():
        for keyword in keywords:
            pattern = r"(?<!\w)" + re.escape(keyword) + r"(?!\w)"

            if re.search(pattern, text):
                found_skills.append(skill)
                break

    return found_skills


def calculate_content_similarity(resume_text, job_description):
    if not resume_text.strip() or not job_description.strip():
        return 0

    try:
        vectorizer = TfidfVectorizer(stop_words="english")
        text_matrix = vectorizer.fit_transform(
            [resume_text, job_description]
        )

        similarity = cosine_similarity(
            text_matrix[0:1],
            text_matrix[1:2]
        )[0][0]

        return round(float(similarity) * 100)

    except ValueError:
        return 0


def analyze_skills(resume_text, job_description):
    resume_skills = extract_skills(resume_text)
    required_skills = extract_skills(job_description)

    matched_skills = [
        skill for skill in required_skills
        if skill in resume_skills
    ]

    missing_skills = [
        skill for skill in required_skills
        if skill not in resume_skills
    ]

    if required_skills:
        match_percentage = round(
            len(matched_skills) / len(required_skills) * 100
        )
    else:
        match_percentage = 0

    content_similarity = calculate_content_similarity(
        resume_text,
        job_description
    )

    career_readiness_score = round(
        (0.70 * match_percentage) +
        (0.30 * content_similarity)
    )

    return {
        "resume_skills": resume_skills,
        "required_skills": required_skills,
        "matched_skills": matched_skills,
        "missing_skills": missing_skills,
        "match_percentage": match_percentage,
        "content_similarity": content_similarity,
        "career_readiness_score": career_readiness_score
    }


def generate_recommendations(missing_skills):
    recommendations = []

    for skill in missing_skills:
        course, platform, url = LEARNING_RESOURCES.get(
            skill,
            ("Beginner Learning Resource", "Online Learning", "https://www.google.com/")
        )

        recommendations.append({
            "skill": skill,
            "course": course,
            "platform": platform,
            "url": url,
            "project": PROJECT_IDEAS.get(
                skill,
                "Build a small practical project using this skill."
            )
        })

    return recommendations


def generate_roadmap(missing_skills):
    roadmap = []

    for index, skill in enumerate(missing_skills, start=1):
        roadmap.append({
            "stage": index,
            "skill": skill,
            "task": f"Learn the fundamentals of {skill}, practise examples, and complete exercises.",
            "project": PROJECT_IDEAS.get(
                skill,
                f"Build a small project using {skill}."
            )
        })

    return roadmap


def generate_resume_improvements(resume_text, job_description):
    """
    Generate rule-based resume improvement suggestions.
    This function does not invent skills, metrics, or achievements.
    """

    improvements = []

    # Find resume lines that contain common weak phrases.
    lines = [
        line.strip(" •\t-")
        for line in resume_text.splitlines()
        if line.strip()
    ]

    for line in lines:
        improved_line = line
        found_weak_phrase = None

        for weak_phrase, stronger_phrase in WEAK_PHRASES.items():
            pattern = re.compile(
                re.escape(weak_phrase),
                re.IGNORECASE
            )

            if pattern.search(improved_line):
                improved_line = pattern.sub(
                    stronger_phrase,
                    improved_line,
                    count=1
                )
                found_weak_phrase = weak_phrase
                break

        if found_weak_phrase and improved_line != line:
            improvements.append({
                "original": line,
                "suggested": improved_line,
                "reason": (
                    f"Replace the weak phrase '{found_weak_phrase}' "
                    "with a clearer action-oriented expression."
                )
            })

        if len(improvements) >= 5:
            break

    # Detect which common resume sections are present.
    resume_lower = resume_text.lower()
    present_sections = []
    missing_sections = []

    for section, keywords in RESUME_SECTIONS.items():
        found = any(
            re.search(
                r"(?<!\w)" + re.escape(keyword) + r"(?!\w)",
                resume_lower
            )
            for keyword in keywords
        )

        if found:
            present_sections.append(section)
        else:
            missing_sections.append(section)

    # Give job-specific suggestions based on the detected skills.
    required_skills = extract_skills(job_description)
    resume_skills = extract_skills(resume_text)

    missing_job_skills = [
        skill for skill in required_skills
        if skill not in resume_skills
    ]

    job_tips = []

    if missing_job_skills:
        job_tips.append(
            "Consider adding relevant experience or project evidence "
            "for these job requirements, if you genuinely have them: "
            + ", ".join(missing_job_skills)
            + "."
        )
    else:
        job_tips.append(
            "Your resume contains the supported skills detected "
            "in this job description. Make sure your experience "
            "and projects demonstrate how you used them."
        )

    job_tips.append(
        "Use clear action verbs and explain your actual contribution "
        "in projects, internships, and experience."
    )

    job_tips.append(
        "Where possible, include genuine measurable results, "
        "such as time saved, records analysed, or project performance."
    )

    return {
        "improvements": improvements,
        "present_sections": present_sections,
        "missing_sections": missing_sections,
        "job_tips": job_tips
    }


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/analyze", methods=["POST"])
def analyze():
    if "resume" not in request.files:
        return "Please upload your resume."

    file = request.files["resume"]
    job_description = request.form.get("job_description", "").strip()

    if file.filename == "":
        return "Please select a resume file."

    if not job_description:
        return "Please enter a job description."

    if not allowed_file(file.filename):
        return "Only PDF and DOCX files are supported."

    original_filename = secure_filename(file.filename)
    extension = original_filename.rsplit(".", 1)[1].lower()
    unique_filename = f"{uuid.uuid4().hex}.{extension}"

    file_path = os.path.join(
        app.config["UPLOAD_FOLDER"],
        unique_filename
    )

    file.save(file_path)

    try:
        if extension == "pdf":
            resume_text = extract_pdf_text(file_path)
        else:
            resume_text = extract_docx_text(file_path)

    except Exception:
        return "We could not read this file. Please try another PDF or DOCX."

    finally:
        if os.path.exists(file_path):
            os.remove(file_path)

    if not resume_text.strip():
        return "No readable text was found. Please upload a text-based resume."

    results = analyze_skills(resume_text, job_description)

    if not results["required_skills"]:
        return (
            "No supported skills were detected in the job description. "
            "Please include skills such as Python, SQL, Machine Learning, or Java."
        )

    recommendations = generate_recommendations(
        results["missing_skills"]
    )

    roadmap = generate_roadmap(
        results["missing_skills"]
    )

    career_recommendations = recommend_career_roles(
        results["resume_skills"]
    )

    interview_questions = generate_interview_questions(
        results["missing_skills"]
    )

    # New resume improvement feature.
    resume_improvements = generate_resume_improvements(
        resume_text,
        job_description
    )

    report_filename = f"{uuid.uuid4().hex}.pdf"
    report_path = os.path.join(
        app.config["REPORT_FOLDER"],
        report_filename
    )

    try:
        generate_pdf_report(
            results,
            recommendations,
            roadmap,
            career_recommendations,
            report_path,
            interview_questions
        )
    except Exception:
        app.logger.exception("PDF report generation failed.")
        return "The analysis was successful, but the PDF report could not be created."

    return render_template(
        "result.html",
        results=results,
        recommendations=recommendations,
        roadmap=roadmap,
        career_recommendations=career_recommendations,
        interview_questions=interview_questions,
        resume_improvements=resume_improvements,
        report_filename=report_filename
    )


@app.route("/download-report/<filename>")
def download_report(filename):
    if not re.fullmatch(r"[a-f0-9]{32}\.pdf", filename):
        abort(404)

    report_path = os.path.join(
        app.config["REPORT_FOLDER"],
        filename
    )

    if not os.path.isfile(report_path):
        abort(404)

    response = send_file(
        report_path,
        as_attachment=True,
        download_name="SkillBridge_AI_Report.pdf",
        mimetype="application/pdf"
    )

    response.call_on_close(
        lambda: os.path.exists(report_path) and os.remove(report_path)
    )

    return response


if __name__ == "__main__":
    app.run(debug=True)
