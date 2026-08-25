class RecommendationEngine:

    @staticmethod
    def generate(
        gaps: list[dict],
    ) -> list[dict]:

        recommendations = []

        for gap in gaps[:5]:

            skill = gap.get(
                "skill",
                "",
            )

            importance = gap.get(
                "importance",
                0,
            )


            priority = "low"

            if importance >= 8:
                priority = "high"

            elif importance >= 5:
                priority = "medium"


            recommendations.append(
                {
                    "skill": skill,
                    "priority": priority,
                    "importance": importance,
                    "message": (
                        f"Improve {skill} "
                        "to increase job match score."
                    ),
                }
            )


        return recommendations