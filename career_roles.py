CAREER_ROLES = {
    "Data Analyst": [
        "Python",
        "SQL",
        "Excel",
        "Data Analysis",
        "Power BI"
    ],

    "Machine Learning Engineer": [
        "Python",
        "Machine Learning",
        "Deep Learning",
        "TensorFlow",
        "PyTorch"
    ],

    "Frontend Developer": [
        "HTML",
        "CSS",
        "JavaScript",
        "React"
    ],

    "Python Backend Developer": [
        "Python",
        "Flask",
        "REST API",
        "SQL",
        "Git"
    ],

    "Full Stack Developer": [
        "HTML",
        "CSS",
        "JavaScript",
        "React",
        "Node.js",
        "SQL"
    ],

    "Cloud Engineer": [
        "AWS",
        "Azure",
        "Docker",
        "Git"
    ],

    "Database Developer": [
        "SQL",
        "MySQL",
        "MongoDB",
        "Python"
    ],

    "NLP Engineer": [
        "Python",
        "Machine Learning",
        "Natural Language Processing",
        "Deep Learning"
    ]
}


def recommend_career_roles(resume_skills):

    recommendations = []

    for role, required_skills in CAREER_ROLES.items():

        matched_skills = [
            skill for skill in required_skills
            if skill in resume_skills
        ]

        missing_skills = [
            skill for skill in required_skills
            if skill not in resume_skills
        ]

        score = round(
            len(matched_skills) / len(required_skills) * 100
        )

        recommendations.append({
            "role": role,
            "score": score,
            "matched_skills": matched_skills,
            "missing_skills": missing_skills,
            "required_skills": required_skills
        })

    recommendations.sort(
        key=lambda item: item["score"],
        reverse=True
    )

    return recommendations[:3]