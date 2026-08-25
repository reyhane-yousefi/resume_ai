class ExperienceScorer:

    @classmethod
    def score(
        cls,
        extracted: dict,
    ) -> dict:

        action_count = len(
            extracted.get(
                "action_verbs",
                [],
            )
        )

        impact_count = len(
            extracted.get(
                "impact_words",
                [],
            )
        )

        metric_count = len(
            extracted.get(
                "metrics",
                [],
            )
        )

        score = (
            action_count * 5
            + impact_count * 8
            + metric_count * 12
        )

        score = min(
            score,
            100,
        )

        if score >= 80:
            level = "excellent"
        elif score >= 60:
            level = "good"
        elif score >= 40:
            level = "average"
        else:
            level = "weak"

        return {
            "score": score,
            "level": level,
            "action_verbs": action_count,
            "impact_words": impact_count,
            "metrics": metric_count,
        }