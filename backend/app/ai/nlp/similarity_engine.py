from difflib import SequenceMatcher


class SimilarityEngine:
    """
    General similarity calculations.

    Responsibilities:

    - Text similarity
    - Candidate comparison

    Embedding based similarity
    is handled by EmbeddingService.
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


    @classmethod
    def best_match(
        cls,
        text: str,
        candidates: list[str],
    ) -> tuple[str | None, float]:

        if not text or not candidates:
            return (
                None,
                0.0,
            )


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