class CoverageCalculator:
    """
    Calculates skill coverage between resume
    and job requirements.

    Uses weighted importance when available.

    This allows better matching accuracy
    because important skills have higher impact.
    """

    @staticmethod
    def calculate(
        matched: list[str],
        required: list[dict],
    ) -> int:


        if not required:
            return 0


        matched_names = {
            skill.lower()
            for skill in matched
        }


        total_weight = 0
        matched_weight = 0


        for skill in required:

            name = (
                skill.get("name")
                or skill.get("skill")
            )

            importance = skill.get(
                "importance",
                1,
            )


            total_weight += importance


            if (
                name
                and name.lower()
                in matched_names
            ):
                matched_weight += importance


        if total_weight == 0:
            return 0


        return round(
            matched_weight
            /
            total_weight
            *
            100
        )