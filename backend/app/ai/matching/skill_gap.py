class SkillGapAnalyzer:
    """
    Analyzes missing skills between
    required job skills and matched resume skills.

    Output is prioritized by skill importance.

    Future extensions:

    - Learning recommendations
    - Course suggestions
    - Career roadmap
    """

    @staticmethod
    def analyze(
        required: list[dict],
        matched_names: set[str],
    ) -> list[dict]:


        gaps = []


        normalized_matched = {
            name.lower()
            for name in matched_names
        }


        for skill in required:

            skill_name = (
                skill.get("name")
                or skill.get("skill")
            )


            if not skill_name:
                continue


            if skill_name.lower() not in normalized_matched:

                gaps.append(
                    {
                        "skill": skill_name,

                        "importance": skill.get(
                            "importance",
                            1,
                        ),

                        "category": skill.get(
                            "category",
                            "Unknown",
                        ),

                    }
                )


        gaps.sort(
            key=lambda item: item["importance"],
            reverse=True,
        )


        return gaps