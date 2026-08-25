class EvidenceRanker:
    """
    Ranks experience evidences by importance.
    """

    ACTION_VERBS = {
        "designed": 10,
        "implemented": 9,
        "built": 8,
        "developed": 8,
        "optimized": 9,
        "led": 10,
        "managed": 8,
        "created": 7,
        "improved": 8,
        "migrated": 8,
        "automated": 9,
        "deployed": 8,
        "scaled": 10,
        "maintained": 6,
    }

    @classmethod
    def rank(
        cls,
        evidences: list[dict],
    ) -> list[dict]:

        ranked = []

        for item in evidences:

            score = cls.ACTION_VERBS.get(
                item["keyword"].lower(),
                5,
            )

            ranked.append(
                {
                    **item,
                    "importance": score,
                }
            )

        return sorted(
            ranked,
            key=lambda x: x["importance"],
            reverse=True,
        )