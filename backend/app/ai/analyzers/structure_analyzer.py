import re


class StructureAnalyzer:

    REQUIRED_SECTIONS = {
        "summary": [
            "summary",
            "profile",
            "objective",
            "about",
        ],
        "experience": [
            "experience",
            "work experience",
            "employment",
            "professional experience",
        ],
        "education": [
            "education",
            "academic",
            "degree",
        ],
        "skills": [
            "skills",
            "technical skills",
            "technologies",
        ],
        "projects": [
            "projects",
            "personal projects",
            "professional projects",
        ],
        "certificates": [
            "certificate",
            "certifications",
        ],
    }


    @classmethod
    def analyze(
        cls,
        text: str,
    ) -> dict:

        text_lower = text.lower()

        word_count = len(
            re.findall(
                r"\w+",
                text,
            )
        )


        sections = {}

        for section, keywords in cls.REQUIRED_SECTIONS.items():

            sections[section] = any(
                keyword in text_lower
                for keyword in keywords
            )


        score = 0


        weights = {
            "summary": 15,
            "experience": 30,
            "education": 15,
            "skills": 20,
            "projects": 15,
            "certificates": 5,
        }


        for key, value in sections.items():

            if value:
                score += weights[key]


        if word_count >= 250:
            score += 5

        elif word_count < 100:
            score -= 10


        score = max(
            min(score, 100),
            0,
        )


        return {
            "score": score,
            "word_count": word_count,

            "has_summary": sections["summary"],
            "has_experience": sections["experience"],
            "has_education": sections["education"],
            "has_skills": sections["skills"],
            "has_projects": sections["projects"],
            "has_certificates": sections["certificates"],

            "sections": sections,
        }