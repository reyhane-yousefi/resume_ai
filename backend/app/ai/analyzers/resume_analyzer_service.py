from sqlalchemy.orm import Session

from app.ai.analyzers.ats_analyzer import ATSAnalyzer
from app.ai.analyzers.keyword_analyzer import KeywordAnalyzer
from app.ai.analyzers.role_analyzer import RoleAnalyzer
from app.ai.analyzers.skill_analyzer import SkillAnalyzer
from app.ai.analyzers.structure_analyzer import StructureAnalyzer
from app.ai.analyzers.experience_analyzer import ExperienceAnalyzer

from app.ai.scoring.penalty import PenaltyEngine
from app.ai.scoring.scoring_engine import ScoringEngine


class ResumeAnalyzerService:

    ENGINE_NAME = "resume-ai"
    ANALYSIS_VERSION = 3

    @classmethod
    def analyze(
        cls,
        *,
        db: Session,
        resume_text: str,
        job_role: str,
    ) -> dict:

        skills = SkillAnalyzer.analyze(
            db=db,
            text=resume_text,
            role=job_role,
        )

        structure = StructureAnalyzer.analyze(
            text=resume_text,
        )

        role_analysis = RoleAnalyzer.analyze(
            db=db,
            text=resume_text,
            role=job_role,
        )

        experience = ExperienceAnalyzer.analyze(
            text=resume_text,
        )

        ats = ATSAnalyzer.analyze(
            text=resume_text,
        )

        keywords = KeywordAnalyzer.analyze(
            db=db,
            text=resume_text,
        )

        penalty = PenaltyEngine.calculate(
            structure=structure,
            ats=ats,
            skills=skills,
            role_analysis=role_analysis,
        )

        score = ScoringEngine.calculate(
            skills=skills,
            structure=structure,
            role_analysis=role_analysis,
            experience=experience,
            ats=ats,
            keywords=keywords,
            penalty=penalty,
        )

        suggestions = cls._build_suggestions(
            ats=ats,
            penalty=penalty,
            role_analysis=role_analysis,
            skills=skills,
        )

        return {
            "metadata": {
                "engine": cls.ENGINE_NAME,
                "analysis_version": cls.ANALYSIS_VERSION,
            },

            "summary": {
                "role": job_role,
                "score": score["score"],
                "raw_score": score["raw_score"],
                "penalty": score["penalty"],
                "grade": score["grade"],
                "breakdown": score["breakdown"],
            },

            "analysis": {
                "skills": skills,
                "structure": structure,
                "experience": experience,
                "role": role_analysis,
                "ats": ats,
                "keywords": keywords,
            },

            "suggestions": suggestions,
        }

    @staticmethod
    def _build_suggestions(
        *,
        ats: dict,
        penalty: dict,
        role_analysis: dict,
        skills: dict,
    ) -> list[dict]:

        suggestions = []

        for issue in ats.get("issues", []):
            suggestions.append(
                {
                    "type": "ats",
                    "priority": "medium",
                    "message": issue,
                }
            )

        for item in penalty.get("details", []):
            if not isinstance(item, dict):
                continue

            reason = item.get("reason")

            if not reason:
                continue

            suggestions.append(
                {
                    "type": "penalty",
                    "priority": "high",
                    "message": reason,
                }
            )

        missing = role_analysis.get(
            "missing_skills",
            [],
        )

        if missing:
            suggestions.append(
                {
                    "type": "skills",
                    "priority": "high",
                    "message": (
                        "Missing important skills: "
                        + ", ".join(missing)
                    ),
                }
            )
        if skills.get("coverage", 0) < 50:
            suggestions.append(
                {
                    "type": "coverage",
                    "priority": "medium",
                    "message": (
                        "Low technical skill coverage."
                    ),
                }
            )

        unique = []
        seen = set()

        for item in suggestions:
            if not isinstance(item, dict):
                continue

            message = item.get("message", "")

            if not message:
                continue

            key = (
                item.get("type", ""),
                message,
            )

            if key in seen:
                continue

            seen.add(key)
            unique.append(item)

        return unique