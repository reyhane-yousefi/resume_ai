class ImportanceCalculator:

    @staticmethod
    def calculate(
        matched: list[dict],
        required: list[dict],
    ) -> dict:

        if not required:
            return {
                "score": 0,
                "earned_importance": 0,
                "total_importance": 0,
            }


        earned = sum(
            item.get(
                "importance",
                0,
            )
            for item in matched
        )


        total = sum(
            item.get(
                "importance",
                0,
            )
            for item in required
        )


        if total == 0:
            return {
                "score": 0,
                "earned_importance": earned,
                "total_importance": total,
            }


        score = round(
            earned / total * 100
        )


        return {
            "score": score,
            "earned_importance": earned,
            "total_importance": total,
        }