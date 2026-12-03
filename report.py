
import os
from xml.sax.saxutils import escape

from reportlab.lib.pagesizes import A4
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle,
    PageBreak,
    HRFlowable,
)
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER, TA_LEFT
from reportlab.lib.units import mm


# ==========================================
# COLOURS
# ==========================================

PURPLE = colors.HexColor("#4338ca")
DARK_PURPLE = colors.HexColor("#1e1b4b")
LIGHT_PURPLE = colors.HexColor("#eef2ff")
PALE_PURPLE = colors.HexColor("#f5f3ff")
GREEN = colors.HexColor("#15803d")
LIGHT_GREEN = colors.HexColor("#dcfce7")
RED = colors.HexColor("#b91c1c")
LIGHT_RED = colors.HexColor("#fee2e2")
DARK_TEXT = colors.HexColor("#334155")
GREY = colors.HexColor("#64748b")
LIGHT_GREY = colors.HexColor("#f8fafc")
BORDER = colors.HexColor("#e2e8f0")


# ==========================================
# HELPER FUNCTIONS
# ==========================================

def safe_text(value):
    """Safely convert dynamic values into ReportLab-compatible text."""
    return escape(str(value if value is not None else ""))


def create_bullet_list(items):
    """Create a readable list of items."""
    if not items:
        return Paragraph("None identified.", styles["BodyText"])

    paragraphs = []

    for item in items:
        paragraphs.append(
            Paragraph(
                f"&bull; {safe_text(item)}",
                styles["BodyText"]
            )
        )

    return paragraphs


# ==========================================
# PDF REPORT GENERATOR
# ==========================================

def generate_pdf_report(
    results,
    recommendations,
    roadmap,
    career_recommendations,
    output_path,
    interview_questions=None
):

    os.makedirs(
        os.path.dirname(output_path) or ".",
        exist_ok=True
    )

    # --------------------------------------
    # DOCUMENT SETTINGS
    # --------------------------------------

    page_width, page_height = A4

    document = SimpleDocTemplate(
        output_path,
        pagesize=A4,
        rightMargin=45,
        leftMargin=45,
        topMargin=65,
        bottomMargin=55,
        title="SkillBridge AI Resume Analysis Report",
        author="SkillBridge AI",
    )

    # --------------------------------------
    # STYLES
    # --------------------------------------

    global styles
    base_styles = getSampleStyleSheet()

    styles = {}

    styles["Title"] = ParagraphStyle(
        "ReportTitle",
        parent=base_styles["Title"],
        fontName="Helvetica-Bold",
        fontSize=27,
        leading=33,
        alignment=TA_CENTER,
        textColor=DARK_PURPLE,
        spaceAfter=8,
    )

    styles["Subtitle"] = ParagraphStyle(
        "ReportSubtitle",
        parent=base_styles["Normal"],
        fontSize=12,
        leading=18,
        alignment=TA_CENTER,
        textColor=GREY,
        spaceAfter=15,
    )

    styles["Section"] = ParagraphStyle(
        "SectionHeading",
        parent=base_styles["Heading2"],
        fontName="Helvetica-Bold",
        fontSize=15,
        leading=19,
        textColor=PURPLE,
        spaceBefore=17,
        spaceAfter=9,
    )

    styles["Subheading"] = ParagraphStyle(
        "Subheading",
        parent=base_styles["Heading3"],
        fontName="Helvetica-Bold",
        fontSize=11,
        leading=15,
        textColor=DARK_PURPLE,
        spaceBefore=9,
        spaceAfter=5,
    )

    styles["BodyText"] = ParagraphStyle(
        "ReportBody",
        parent=base_styles["BodyText"],
        fontName="Helvetica",
        fontSize=9,
        leading=14,
        textColor=DARK_TEXT,
        spaceAfter=5,
    )

    styles["Small"] = ParagraphStyle(
        "SmallText",
        parent=styles["BodyText"],
        fontSize=8,
        leading=12,
        textColor=GREY,
    )

    styles["Score"] = ParagraphStyle(
        "ScoreNumber",
        parent=base_styles["Normal"],
        fontName="Helvetica-Bold",
        fontSize=22,
        leading=26,
        alignment=TA_CENTER,
        textColor=PURPLE,
    )

    styles["ScoreLabel"] = ParagraphStyle(
        "ScoreLabel",
        parent=base_styles["Normal"],
        fontSize=8,
        leading=11,
        alignment=TA_CENTER,
        textColor=GREY,
    )

    styles["CardHeading"] = ParagraphStyle(
        "CardHeading",
        parent=base_styles["Normal"],
        fontName="Helvetica-Bold",
        fontSize=10,
        leading=14,
        textColor=DARK_PURPLE,
        spaceAfter=5,
    )

    styles["Question"] = ParagraphStyle(
        "QuestionText",
        parent=styles["BodyText"],
        fontName="Helvetica-Bold",
        textColor=DARK_PURPLE,
        spaceBefore=6,
        spaceAfter=4,
    )

    styles["Answer"] = ParagraphStyle(
        "AnswerText",
        parent=styles["BodyText"],
        leftIndent=10,
        textColor=colors.HexColor("#166534"),
    )

    styles["Footer"] = ParagraphStyle(
        "FooterText",
        parent=base_styles["Normal"],
        fontSize=8,
        alignment=TA_CENTER,
        textColor=GREY,
    )

    story = []

    # ======================================
    # PAGE HEADER AND FOOTER
    # ======================================

    def draw_page(canvas, doc):
        canvas.saveState()

        canvas.setStrokeColor(BORDER)
        canvas.setLineWidth(0.6)

        canvas.line(
            45,
            page_height - 42,
            page_width - 45,
            page_height - 42
        )

        canvas.setFont("Helvetica-Bold", 9)
        canvas.setFillColor(PURPLE)

        canvas.drawString(
            45,
            page_height - 32,
            "SKILLBRIDGE AI"
        )

        canvas.setFont("Helvetica", 8)
        canvas.setFillColor(GREY)

        canvas.drawRightString(
            page_width - 45,
            page_height - 32,
            "RESUME ANALYSIS REPORT"
        )

        canvas.line(
            45,
            38,
            page_width - 45,
            38
        )

        canvas.setFont("Helvetica", 8)
        canvas.setFillColor(GREY)

        canvas.drawString(
            45,
            25,
            "Generated by SkillBridge AI"
        )

        canvas.drawRightString(
            page_width - 45,
            25,
            f"Page {doc.page}"
        )

        canvas.restoreState()

    # ======================================
    # TITLE SECTION
    # ======================================

    story.append(Spacer(1, 20))

    story.append(
        Paragraph("SkillBridge AI", styles["Title"])
    )

    story.append(
        Paragraph(
            "Resume Skill Gap Analysis Report",
            styles["Subtitle"]
        )
    )

    story.append(
        HRFlowable(
            width="100%",
            thickness=2,
            color=PURPLE,
            spaceBefore=5,
            spaceAfter=17
        )
    )

    story.append(
        Paragraph(
            "Your career analysis at a glance",
            styles["Section"]
        )
    )

    story.append(
        Paragraph(
            "This report evaluates your resume against the "
            "job description you provided and highlights "
            "your current skills, areas to improve, and "
            "possible career development steps.",
            styles["BodyText"]
        )
    )

    # ======================================
    # SCORE CARDS
    # ======================================

    career_score = results.get("career_readiness_score", 0)
    match_score = results.get("match_percentage", 0)
    similarity_score = results.get("content_similarity", 0)

    score_data = [
        [
            Paragraph(
                f"{safe_text(career_score)}%",
                styles["Score"]
            ),
            Paragraph(
                f"{safe_text(match_score)}%",
                styles["Score"]
            ),
            Paragraph(
                f"{safe_text(similarity_score)}%",
                styles["Score"]
            ),
        ],
        [
            Paragraph(
                "Career Readiness",
                styles["ScoreLabel"]
            ),
            Paragraph(
                "Job Match",
                styles["ScoreLabel"]
            ),
            Paragraph(
                "Content Similarity",
                styles["ScoreLabel"]
            ),
        ],
    ]

    score_table = Table(
        score_data,
        colWidths=[168, 168, 168],
        rowHeights=[42, 25],
    )

    score_table.setStyle(
        TableStyle([
            ("BACKGROUND", (0, 0), (-1, -1), PALE_PURPLE),
            ("BOX", (0, 0), (-1, -1), 0.8, BORDER),
            ("INNERGRID", (0, 0), (-1, -1), 0.5, BORDER),
            ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
            ("LEFTPADDING", (0, 0), (-1, -1), 8),
            ("RIGHTPADDING", (0, 0), (-1, -1), 8),
            ("TOPPADDING", (0, 0), (-1, -1), 7),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 7),
        ])
    )

    story.append(score_table)
    story.append(Spacer(1, 10))

    story.append(
        Paragraph(
            "<b>Score calculation:</b> Career Readiness Score "
            "= 70% Skill Match + 30% Content Similarity. "
            "These scores are indicative and do not predict "
            "hiring success.",
            styles["Small"]
        )
    )

    # ======================================
    # JOB DESCRIPTION MATCH ANALYSIS
    # ======================================

    story.append(
        Paragraph(
            "Job Description Match Analysis",
            styles["Section"]
        )
    )

    required_skills = results.get("required_skills", [])
    matched_skills = results.get("matched_skills", [])
    missing_skills = results.get("missing_skills", [])

    story.append(
        Paragraph(
            f"<b>Required skills identified:</b> "
            f"{len(required_skills)}",
            styles["BodyText"]
        )
    )

    story.append(
        Paragraph(
            f"<b>Matching skills:</b> "
            f"{len(matched_skills)}",
            styles["BodyText"]
        )
    )

    story.append(
        Paragraph(
            f"<b>Missing skills:</b> "
            f"{len(missing_skills)}",
            styles["BodyText"]
        )
    )

    story.append(
        Paragraph(
            "Skills required by the job description",
            styles["Subheading"]
        )
    )

    story.extend(create_bullet_list(required_skills))

    story.append(
        Paragraph(
            "Skills you already have",
            styles["Subheading"]
        )
    )

    story.extend(create_bullet_list(matched_skills))

    story.append(
        Paragraph(
            "Skills you should improve",
            styles["Subheading"]
        )
    )

    story.extend(create_bullet_list(missing_skills))

    # ======================================
    # RESUME SKILL ANALYSIS
    # ======================================

    story.append(
        Paragraph(
            "Skills Found in Your Resume",
            styles["Section"]
        )
    )

    resume_skills = results.get("resume_skills", [])

    story.extend(create_bullet_list(resume_skills))

    # ======================================
    # CAREER ROLE RECOMMENDATIONS
    # ======================================

    story.append(
        Paragraph(
            "Recommended Career Roles",
            styles["Section"]
        )
    )

    story.append(
        Paragraph(
            "These role recommendations are based on the "
            "overlap between your detected resume skills "
            "and the skills associated with each career role.",
            styles["BodyText"]
        )
    )

    if career_recommendations:

        for index, role in enumerate(
            career_recommendations,
            start=1
        ):

            story.append(
                Paragraph(
                    f"{index}. {safe_text(role.get('role', 'Career Role'))}",
                    styles["Subheading"]
                )
            )

            story.append(
                Paragraph(
                    f"<b>Skill compatibility:</b> "
                    f"{safe_text(role.get('score', 0))}%",
                    styles["BodyText"]
                )
            )

            story.append(
                Paragraph(
                    "<b>Skills you have:</b>",
                    styles["BodyText"]
                )
            )

            story.extend(
                create_bullet_list(
                    role.get("matched_skills", [])
                )
            )

            story.append(
                Paragraph(
                    "<b>Skills to learn:</b>",
                    styles["BodyText"]
                )
            )

            story.extend(
                create_bullet_list(
                    role.get("missing_skills", [])
                )
            )

    else:

        story.append(
            Paragraph(
                "No career recommendations available.",
                styles["BodyText"]
            )
        )

    # ======================================
    # LEARNING RECOMMENDATIONS
    # ======================================

    story.append(
        Paragraph(
            "Personalized Learning Recommendations",
            styles["Section"]
        )
    )

    if recommendations:

        for item in recommendations:

            story.append(
                Paragraph(
                    safe_text(item.get("skill", "Skill")),
                    styles["Subheading"]
                )
            )

            story.append(
                Paragraph(
                    f"<b>Course:</b> "
                    f"{safe_text(item.get('course', 'Not available'))}",
                    styles["BodyText"]
                )
            )

            story.append(
                Paragraph(
                    f"<b>Platform:</b> "
                    f"{safe_text(item.get('platform', 'Not available'))}",
                    styles["BodyText"]
                )
            )

            story.append(
                Paragraph(
                    f"<b>Project idea:</b> "
                    f"{safe_text(item.get('project', 'Not available'))}",
                    styles["BodyText"]
                )
            )

            story.append(Spacer(1, 7))

    else:

        story.append(
            Paragraph(
                "No learning recommendations available.",
                styles["BodyText"]
            )
        )

    # ======================================
    # PERSONALIZED LEARNING ROADMAP
    # ======================================

    story.append(
        Paragraph(
            "Your Personalized Learning Roadmap",
            styles["Section"]
        )
    )

    if roadmap:

        for stage in roadmap:

            story.append(
                Paragraph(
                    f"Stage {safe_text(stage.get('stage', ''))}: "
                    f"{safe_text(stage.get('skill', 'Skill'))}",
                    styles["Subheading"]
                )
            )

            story.append(
                Paragraph(
                    f"<b>Task:</b> "
                    f"{safe_text(stage.get('task', 'Not available'))}",
                    styles["BodyText"]
                )
            )

            story.append(
                Paragraph(
                    f"<b>Project:</b> "
                    f"{safe_text(stage.get('project', 'Not available'))}",
                    styles["BodyText"]
                )
            )

            story.append(Spacer(1, 7))

    else:

        story.append(
            Paragraph(
                "No learning roadmap available.",
                styles["BodyText"]
            )
        )

    # ======================================
    # INTERVIEW PREPARATION
    # ======================================

    story.append(
        Paragraph(
            "Personalized Interview Preparation",
            styles["Section"]
        )
    )

    story.append(
        Paragraph(
            "Practice the following questions to strengthen "
            "your understanding of the skills identified "
            "during the analysis.",
            styles["BodyText"]
        )
    )

    if interview_questions:

        for skill, questions in interview_questions.items():

            story.append(
                Paragraph(
                    f"{safe_text(skill)} Interview Questions",
                    styles["Subheading"]
                )
            )

            for index, question_item in enumerate(
                questions,
                start=1
            ):

                # Support both dictionary questions and
                # older plain-text question formats.

                if isinstance(question_item, dict):

                    question_text = question_item.get(
                        "question",
                        "Question not available"
                    )

                    answer_text = question_item.get(
                        "answer",
                        "Sample answer not available"
                    )

                else:

                    question_text = question_item
                    answer_text = "Sample answer not available"

                story.append(
                    Paragraph(
                        f"<b>Q{index}.</b> "
                        f"{safe_text(question_text)}",
                        styles["Question"]
                    )
                )

                story.append(
                    Paragraph(
                        f"<b>Sample Answer:</b> "
                        f"{safe_text(answer_text)}",
                        styles["Answer"]
                    )
                )

                story.append(Spacer(1, 5))

    else:

        story.append(
            Paragraph(
                "No interview questions available.",
                styles["BodyText"]
            )
        )

    # ======================================
    # FINAL NOTE
    # ======================================

    story.append(Spacer(1, 18))

    story.append(
        HRFlowable(
            width="100%",
            thickness=1,
            color=BORDER,
            spaceBefore=5,
            spaceAfter=12
        )
    )

    story.append(
        Paragraph(
            "Your next step starts with learning. "
            "Use this report as a guide to strengthen "
            "your skills and prepare for your career goals.",
            ParagraphStyle(
                "FinalNote",
                parent=styles["BodyText"],
                alignment=TA_CENTER,
                textColor=DARK_PURPLE,
                fontName="Helvetica-Bold",
                fontSize=10,
                leading=16,
            )
        )
    )

    story.append(Spacer(1, 10))

    story.append(
        Paragraph(
            "SKILLBRIDGE AI · BUILD SKILLS. BRIDGE GAPS. MOVE FORWARD.",
            styles["Footer"]
        )
    )

    # ======================================
    # GENERATE PDF
    # ======================================

    document.build(
        story,
        onFirstPage=draw_page,
        onLaterPages=draw_page
    )
