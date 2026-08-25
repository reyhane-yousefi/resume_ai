class ScoringEngine:

    WEIGHTS = {
        "skills": 0.30,
        "structure": 0.15,
        "role": 0.25,
        "experience": 0.20,
        "ats": 0.05,
        "keywords": 0.05,
    }

    MAX_SCORE = 96

    @classmethod
    def calculate(
        cls,
        skills: dict,
        structure: dict,
        role_analysis: dict,
        experience: dict,
        ats: dict,
        keywords: dict,
        penalty: dict,
    ) -> dict:

        skill_score = skills.get(
            "coverage",
            0,
        )

        structure_score = structure.get(
            "score",
            0,
        )

        role_score = role_analysis.get(
            "score",
            0,
        )

        experience_score = experience.get(
            "score",
            0,
        )

        ats_score = cls.calculate_ats_score(
            ats,
        )

        keyword_score = min(
            keywords.get(
                "quality",
                0,
            ),
            100,
        )

        raw_score = round(
            skill_score * cls.WEIGHTS["skills"]
            + structure_score * cls.WEIGHTS["structure"]
            + role_score * cls.WEIGHTS["role"]
            + experience_score * cls.WEIGHTS["experience"]
            + ats_score * cls.WEIGHTS["ats"]
            + keyword_score * cls.WEIGHTS["keywords"]
        )

        penalty_value = penalty.get(
            "total",
            0,
        )

        score_after_penalty = max(
            raw_score - penalty_value,
            0,
        )

        final_score = cls.apply_score_limiters(
            score=score_after_penalty,
            skills=skills,
            experience=experience,
            ats=ats,
            role_analysis=role_analysis,
        )

        return {
            "score": final_score,
            "raw_score": raw_score,
            "penalty": penalty_value,
            "grade": cls.grade(final_score),
            "breakdown": {
                "skills": skill_score,
                "structure": structure_score,
                "role_match": role_score,
                "experience": experience_score,
                "ats": ats_score,
                "keywords": keyword_score,
            },
        }

    @classmethod
    def apply_score_limiters(
        cls,
        score: int,
        skills: dict,
        experience: dict,
        ats: dict,
        role_analysis: dict,
    ) -> int:

        limit = cls.MAX_SCORE

        skill_coverage = skills.get(
            "coverage",
            0,
        )

        experience_score = experience.get(
            "score",
            0,
        )

        ats_score = ats.get(
            "score",
            0,
        )

        role_score = role_analysis.get(
            "score",
            0,
        )

        if skill_coverage < 95:
            limit = min(
                limit,
                92,
            )

        if experience_score < 90:
            limit = min(
                limit,
                93,
            )

        if role_score < 95:
            limit = min(
                limit,
                94,
            )

        if ats_score < 95:
            limit = min(
                limit,
                95,
            )

        if (
            skill_coverage < 95
            or experience_score < 90
            or role_score < 95
            or ats_score < 95
        ):
            limit = min(
                limit,
                95,
            )

        if (
            skill_coverage < 90
            or experience_score < 85
            or role_score < 90
            or ats_score < 90
        ):
            limit = min(
                limit,
                92,
            )

        return max(
            min(
                score,
                limit,
                cls.MAX_SCORE,
            ),
            0,
        )

    @staticmethod
    def calculate_ats_score(
        ats: dict,
    ) -> int:

        issues = ats.get(
            "issues",
            [],
        )
        score = 100 - (
            len(issues) * 10
        )

        return max(
            min(
                score,
                100,
            ),
            0,
        )

    @staticmethod
    def grade(
        score: int,
    ) -> str:

        if score >= 90:
            return "A+"

        if score >= 80:
            return "A"

        if score >= 70:
            return "B"

        if score >= 60:
            return "C"

        return "D"