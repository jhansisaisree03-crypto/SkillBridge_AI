
import re


def detect_resume_sections(resume_text):
    """
    Detect common sections in a resume.
    """

    section_patterns = {
        "Professional Summary": [
            r"professional summary",
            r"summary",
            r"profile",
            r"career objective",
            r"objective"
        ],
        "Education": [
            r"education",
            r"academic background",
            r"educational qualifications"
        ],
        "Work Experience": [
            r"work experience",
            r"professional experience",
            r"employment history",
            r"experience",
            r"internship"
        ],
        "Technical Skills": [
            r"technical skills",
            r"skills",
            r"core competencies",
            r"technical expertise"
        ],
        "Projects": [
            r"projects",
            r"academic projects",
            r"personal projects"
        ],
        "Certifications": [
            r"certifications",
            r"certificates",
            r"courses"
        ],
        "Achievements": [
            r"achievements",
            r"awards",
            r"accomplishments"
        ]
    }

    text = resume_text.lower()
    sections_found = []

    for section, patterns in section_patterns.items():
        for pattern in patterns:
            if re.search(
                r"(?im)^\s*" + pattern + r"\s*:?\s*$",
                text
            ):
                sections_found.append(section)
                break

    missing_sections = [
        section
        for section in section_patterns
        if section not in sections_found
    ]

    return sections_found, missing_sections


def analyze_bullet_points(resume_text):
    """
    Identify weak resume bullet points and provide
    improvement suggestions without inventing achievements.
    """

    lines = resume_text.splitlines()
    bullet_feedback = []

    weak_phrases = {
        "responsible for": "Replace responsibility descriptions with specific actions you performed.",
        "worked on": "Explain exactly what you developed, improved, or completed.",
        "helped with": "Describe your individual contribution more clearly.",
        "involved in": "Mention your actual role and contribution.",
        "good knowledge of": "Show how you applied this skill through a project or task.",
        "familiar with": "Mention a practical example of using this skill.",
        "hardworking": "Demonstrate this quality through a specific achievement."
    }

    for line in lines:
        original = line.strip()

        if not original:
            continue

        is_bullet = re.match(
            r"^(\u2022|[-*]|\d+[.)])\s+",
            original
        )

        if not is_bullet:
            continue

        clean_line = re.sub(
            r"^(\u2022|[-*]|\d+[.)])\s+",
            "",
            original
        ).strip()

        lower_line = clean_line.lower()

        for phrase, issue in weak_phrases.items():
            if phrase in lower_line:
                bullet_feedback.append({
                    "original": clean_line,
                    "issue": issue,
                    "suggestion": (
                        "Try this structure: "
                        "'Developed [what] using [tools or skills] "
                        "to achieve [result].' "
                        "Fill in only details that are true."
                    )
                })
                break

        if len(clean_line.split()) < 5:
            bullet_feedback.append({
                "original": clean_line,
                "issue": "This bullet point may be too short to explain your contribution.",
                "suggestion": (
                    "Add what you did, which tools or skills you used, "
                    "and the outcome."
                )
            })

    return bullet_feedback


def generate_resume_improvements(resume_text):
    """
    Generate a rule-based resume improvement report.
    """

    sections_found, missing_sections = detect_resume_sections(
        resume_text
    )

    bullet_feedback = analyze_bullet_points(
        resume_text
    )

    general_tips = [
        "Use clear section headings so recruiters can quickly understand your resume.",
        "Start project and experience bullet points with strong action verbs.",
        "Include measurable results only when you can verify them.",
        "Mention the technologies and tools you actually used.",
        "Keep formatting consistent throughout the resume.",
        "Check spelling, grammar, and contact information."
    ]

    if "Projects" in missing_sections:
        general_tips.append(
            "Consider adding a Projects section with your academic or personal projects."
        )

    if "Technical Skills" in missing_sections:
        general_tips.append(
            "Consider adding a Technical Skills section listing your relevant skills."
        )

    return {
        "sections_found": sections_found,
        "missing_sections": missing_sections,
        "bullet_feedback": bullet_feedback,
        "general_tips": general_tips
    }
