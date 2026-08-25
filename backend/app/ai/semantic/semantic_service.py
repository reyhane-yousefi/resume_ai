from app.ai.semantic.semantic_matcher import (
    SemanticMatcher,
)

from app.ai.semantic.skill_discovery import (
    SkillDiscovery,
)

from app.ai.semantic.evidence_extractor import (
    EvidenceExtractor,
)


class SemanticService:
    """
    High-level semantic analysis.

    Responsibilities:

    - semantic matching
    - semantic discovery
    - evidence extraction

    Analyzer classes should call this service instead
    of multiple semantic modules directly.
    """

    @classmethod
    def analyze(
        cls,
        *,
        text: str,
        required_skills: list[dict],
    ) -> dict:

        required_skill_names = [
            item["skill"]
            for item in required_skills
        ]

        matches = SemanticMatcher.match(
            text=text,
            candidates=required_skill_names,
        )

        matched_names = {
            item["skill"]
            for item in matches
        }

        missing = sorted(
            set(required_skill_names)
            - matched_names
        )

        discovered = SkillDiscovery.discover(
            text=text,
            missing_skills=missing,
        )

        for item in discovered:

            item["evidence"] = (
                EvidenceExtractor.extract(
                    text,
                    item["skill"],
                )
            )

        return {
            "matches": matches,
            "discovered": discovered,
        }