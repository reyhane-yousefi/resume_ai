from app.ai.matching.skill_gap import SkillGapAnalyzer
from app.ai.matching.recommendation_engine import RecommendationEngine


class ReportGenerator:
    """
    Generates structured resume-job matching reports.

    Responsibilities:

    - Analyze strengths
    - Detect weaknesses
    - Generate improvement priorities
    - Create skill gap report

    Future:

    - LLM recommendations
    - Career roadmap
    - Learning path
    """


    HIGH_SCORE = 80
    MEDIUM_SCORE = 60
    LOW_SCORE = 50


    @classmethod
    def generate(
        cls,
        result: dict,
    ) -> dict:


        strengths = []
        weaknesses = []
        recommendations = []
        skill_gaps = []


        skill_score = result.get(
            "skill_score",
            0,
        )

        semantic_score = result.get(
            "semantic_score",
            0,
        )

        keyword_score = result.get(
            "keyword_score",
            0,
        )

        missing_skills = result.get(
            "missing_skills",
            [],
        )

        matched_skills = result.get(
            "matched_skills",
            [],
        )

        matched_names = {
            item.get("name", "")
            for item in matched_skills
            if isinstance(item, dict)
        }

        skill_gaps = SkillGapAnalyzer.analyze(
            required=missing_skills,
            matched_names=matched_names,
        )

        recommendations = RecommendationEngine.generate(
            gaps=skill_gaps,
        )


        if skill_score >= cls.HIGH_SCORE:

            strengths.append(
                "Strong technical skill coverage."
            )

        elif skill_score >= cls.MEDIUM_SCORE:

            strengths.append(
                "Moderate technical skill coverage."
            )

        else:

            weaknesses.append(
                "Technical skill coverage needs improvement."
            )


            recommendations.append(
                {
                    "type": "skill",
                    "priority": "high",
                    "message": "Add missing technical skills required by the job.",
                }
            )


        if semantic_score >= cls.HIGH_SCORE:

            strengths.append(
                "Resume content is strongly aligned with the job description."
            )

        elif semantic_score < cls.LOW_SCORE:

            weaknesses.append(
                "Resume experience description has weak alignment with the job."
            )


            recommendations.append(
                {
                    "type": "content",
                    "priority": "medium",
                    "message": "Improve project and experience descriptions.",
                }
            )


        if keyword_score < cls.MEDIUM_SCORE:

            weaknesses.append(
                "Important job keywords are missing."
            )


            recommendations.append(
                {
                    "type": "keyword",
                    "priority": "medium",
                    "message": "Add relevant keywords naturally.",
                }
            )


        return {

            **result,

            "strengths": strengths,

            "weaknesses": weaknesses,

            "skill_gaps": skill_gaps,

            "recommendations": recommendations,

        }