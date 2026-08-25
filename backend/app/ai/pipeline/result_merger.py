class ResultMerger:

    @staticmethod
    def merge(
        *,
        rule_engine_result: dict,
        llm_result: dict,
    ) -> dict:

        rule_summary = (
            rule_engine_result.get(
                "summary",
                {},
            )
        )

        rule_score = rule_summary.get(
            "score",
            0,
        )

        rule_grade = rule_summary.get(
            "grade",
            "D",
        )

        llm_result = (
            llm_result
            if isinstance(llm_result, dict)
            else {}
        )

        suggestions = []

        for item in rule_engine_result.get(
            "suggestions",
            [],
        ):
            if isinstance(item, dict):
                suggestions.append(item)

            elif isinstance(item, str):
                suggestions.append(
                    {
                        "type": "rule_engine",
                        "priority": "medium",
                        "message": item,
                    }
                )

        for recommendation in llm_result.get(
            "recommendations",
            [],
        ):
            if isinstance(recommendation, str):
                suggestions.append(
                    {
                        "type": "llm",
                        "priority": "medium",
                        "message": recommendation,
                    }
                )

            elif isinstance(recommendation, dict):
                suggestions.append(
                    recommendation
                )

        unique = []
        seen = set()

        for item in suggestions:

            if not isinstance(item, dict):
                continue

            message = item.get(
                "message",
                "",
            )

            if not message:
                continue

            key = (
                item.get("type", ""),
                message,
            )

            if key in seen:
                continue

            seen.add(key)

            unique.append(item)

        return {
            "score": rule_score,

            "grade": rule_grade,

            "rule_engine": rule_engine_result,

            "llm_analysis": llm_result,

            "summary": llm_result.get(
                "summary",
                "",
            ),

            "recommendations": unique,
        }