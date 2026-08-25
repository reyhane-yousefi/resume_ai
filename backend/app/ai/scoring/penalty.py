class PenaltyEngine:

    MAX_PENALTY = 45


    @staticmethod
    def calculate(
        structure: dict,
        ats: dict,
        skills: dict,
        role_analysis: dict,
    ) -> dict:


        penalties = []

        total_penalty = 0


        def add(
            reason: str,
            points: int,
        ):

            nonlocal total_penalty

            penalties.append(
                {
                    "reason": reason,
                    "points": points,
                }
            )

            total_penalty += points



        if structure.get(
            "word_count",
            0,
        ) < 180:

            add(
                "Resume content is too short.",
                8,
            )



        if not structure.get(
            "has_summary",
            False,
        ):

            add(
                "Summary section is missing.",
                5,
            )



        if not structure.get(
            "has_projects",
            False,
        ):

            add(
                "Projects section is missing.",
                5,
            )



        if not structure.get(
            "has_experience",
            False,
        ):

            add(
                "Experience section is missing.",
                10,
            )



        ats_issues = ats.get(
            "issues",
            [],
        )


        if len(ats_issues) >= 3:

            add(
                "Poor ATS compatibility.",
                8,
            )

        elif len(ats_issues) > 0:

            add(
                "ATS compatibility needs improvement.",
                4,
            )



        if skills.get(
            "coverage",
            0,
        ) < 50:

            add(
                "Low technical skill coverage.",
                8,
            )

        elif skills.get(
            "coverage",
            0,
        ) < 70:

            add(
                "Technical skill coverage is below excellent level.",
                4,
            )



        if role_analysis.get(
            "coverage",
            0,
        ) < 0.60:

            add(
                "Weak role matching.",
                8,
            )

        elif role_analysis.get(
            "coverage",
            0,
        ) < 0.80:

            add(
                "Role matching is not strong enough.",
                4,
            )



        total_penalty = min(
            total_penalty,
            PenaltyEngine.MAX_PENALTY,
        )


        return {

            "total": total_penalty,

            "details": penalties,

        }