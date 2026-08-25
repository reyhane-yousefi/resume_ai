from app.ai.semantic.semantic_matcher import SemanticMatcher
from app.ai.semantic.evidence_extractor import EvidenceExtractor


class SkillDiscovery:
    """
    Discovers hidden skills using semantic similarity.

    This module finds skills that are not explicitly mentioned
    but are strongly related to the resume context.
    """

    THRESHOLD = 0.70

    @classmethod
    def discover(
        cls,
        text: str,
        missing_skills: list[str],
    ) -> list[dict]:

        if not text or not missing_skills:
            return []

        matches = SemanticMatcher.match(
            text=text,
            candidates=missing_skills,
        )

        discovered = []

        for match in matches:

            similarity = match.get(
                "similarity",
                0.0,
            )

            if similarity < cls.THRESHOLD:
                continue

            discovered.append(
                {
                    "skill": match["skill"],
                    "confidence": similarity,
                    "source": "semantic_discovery",
                    "evidence": EvidenceExtractor.extract(
                        text,
                        match["skill"],
                    ),
                }
            )

        return sorted(
            discovered,
            key=lambda item: item["confidence"],
            reverse=True,
        )