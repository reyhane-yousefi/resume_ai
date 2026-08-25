import re

from app.ai.experience.experience_repository import (
    ExperienceRepository,
)


class ExperienceExtractor:

    @classmethod
    def extract(
        cls,
        text: str,
        role: str,
    ) -> dict:

        patterns = ExperienceRepository.load_patterns(
            role,
        )

        text_lower = text.lower()

        action_verbs = [
            word
            for word in patterns.get(
                "action_verbs",
                [],
            )
            if word.lower() in text_lower
        ]

        impact_words = [
            word
            for word in patterns.get(
                "impact_words",
                [],
            )
            if word.lower() in text_lower
        ]

        metrics = re.findall(
            r"\d+%|\d+\+|\$\d+|\d+\s*(users|projects|clients|requests)",
            text_lower,
        )

        return {
            "action_verbs": action_verbs,
            "impact_words": impact_words,
            "metrics": metrics,
        }