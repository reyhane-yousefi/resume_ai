from sqlalchemy.orm import Session

from app.ai.skills.extractor import SkillExtractor
from app.ai.skills.context_validator import SkillContextValidator
from app.ai.skills.role_skill_provider import RoleSkillProvider
from app.ai.skills.skill_coverage import SkillCoverage

from app.ai.semantic.semantic_service import SemanticService


class SkillAnalyzer:
    """
    Resume skill analyzer.

    Responsibilities:

    - Extract skills
    - Validate context
    - Load role requirements
    - Run semantic analysis
    - Calculate coverage

    Business logic is delegated to dedicated services.
    """

    @classmethod
    def analyze(
        cls,
        *,
        db: Session,
        text: str,
        role: str,
    ) -> dict:

        extracted = SkillExtractor.extract(
            db=db,
            text=text,
        )

        validated = []
        categories: dict[str, list[str]] = {}

        for skill in extracted:

            if not SkillContextValidator.validate(
                skill,
                role,
            ):
                continue

            validated.append(skill)

            categories.setdefault(
                skill["category"],
                [],
            ).append(
                skill["skill"]
            )

        required_skill_details = (
            RoleSkillProvider.get_required_skills(
                db=db,
                role=role,
            )
        )

        semantic = SemanticService.analyze(
            text=text,
            required_skills=required_skill_details,
        )

        required_skills = [
            item["skill"]
            for item in required_skill_details
        ]

        found_names = {
            item["skill"]
            for item in validated
        }

        for item in semantic["matches"]:

            if item["skill"] in found_names:
                continue

            validated.append(
                {
                    "skill": item["skill"],
                    "category": "Semantic Match",
                    "confidence": item["similarity"],
                    "similarity": item["similarity"],
                    "source": "semantic_match",
                    "evidence": item.get(
                        "evidence",
                        [],
                    ),
                }
            )

            categories.setdefault(
                "Semantic Match",
                [],
            ).append(
                item["skill"]
            )

        for item in semantic["discovered"]:

            validated.append(
                {
                    "skill": item["skill"],
                    "category": "Semantic Discovery",
                    "confidence": item["confidence"],
                    "source": item["source"],
                    "evidence": item["evidence"],
                }
            )

            categories.setdefault(
                "Semantic Discovery",
                [],
            ).append(
                item["skill"]
            )

        found_names = {
            item["skill"]
            for item in validated
        }

        coverage = SkillCoverage.calculate(
            found_skills=found_names,
            required_skills=required_skills,
        )

        return {
            "found": validated,
            "count": len(validated),
            "categories": categories,
            "semantic_matches": semantic["matches"],
            "discovered_skills": semantic["discovered"],
            **coverage,
        }