class SkillCoverage:
    """
    Calculates skill coverage statistics.

    Responsibilities:

    - matched required skills
    - missing skills
    - coverage percentage

    No NLP or semantic logic belongs here.
    """

    @staticmethod
    def calculate(
        found_skills: set[str],
        required_skills: list[str],
    ) -> dict:

        required = set(required_skills)

        matched = sorted(
            found_skills & required
        )

        missing = sorted(
            required - found_skills
        )

        expected = max(
            len(required),
            1,
        )

        coverage = round(
            len(matched)
            / expected
            * 100
        )

        extra = sorted(
            found_skills - required
        )

        return {

            "matched_required": len(
                matched
            ),

            "expected": expected,

            "coverage": coverage,

            "missing_required": missing,

            "extra_skills": extra,

        }