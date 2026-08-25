import math
from difflib import SequenceMatcher


class SimilarityEngine:
    """
    Calculates text and vector similarity.
    """

    @staticmethod
    def similarity(
        a: str,
        b: str,
    ) -> float:

        if not a or not b:
            return 0.0

        return round(
            SequenceMatcher(
                None,
                a.lower().strip(),
                b.lower().strip(),
            ).ratio(),
            2,
        )


    @staticmethod
    def cosine_similarity(
        a: list[float],
        b: list[float],
    ) -> float:

        if not a or not b:
            return 0.0

        dot_product = sum(
            x * y
            for x, y in zip(a, b)
        )

        magnitude_a = math.sqrt(
            sum(
                x * x
                for x in a
            )
        )

        magnitude_b = math.sqrt(
            sum(
                y * y
                for y in b
            )
        )

        if magnitude_a == 0 or magnitude_b == 0:
            return 0.0

        return round(
            dot_product
            /
            (
                magnitude_a
                *
                magnitude_b
            ),
            2,
        )


    @staticmethod
    def similarity_label(
        score: float,
    ) -> str:

        if score >= 0.85:
            return "high"

        if score >= 0.70:
            return "medium"

        return "low"


    @classmethod
    def best_match(
        cls,
        text: str,
        candidates: list[str],
    ) -> tuple[str | None, float]:

        best_candidate = None
        best_score = 0.0

        for candidate in candidates:

            score = cls.similarity(
                text,
                candidate,
            )

            if score > best_score:
                best_score = score
                best_candidate = candidate

        return (
            best_candidate,
            best_score,
        )