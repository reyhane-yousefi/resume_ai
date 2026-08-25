from app.ai.semantic.embedding_service import EmbeddingService
from app.ai.semantic.similarity import SimilarityEngine


class SemanticMatcher:
    """
    Matches resume text with required skills using embeddings.

    Supports required skills returned either as:
    - strings
    - dictionaries containing a "skill" field
    """

    THRESHOLD = 0.65

    @classmethod
    def match(
        cls,
        text: str,
        candidates: list,
    ) -> list[dict]:

        if not text or not candidates:
            return []

        resume_embedding = EmbeddingService.embed(
            text
        )

        results = []

        for candidate in candidates:

            if isinstance(candidate, dict):
                skill_name = candidate.get("skill")

                if not skill_name:
                    continue

                category = candidate.get(
                    "category"
                )

                importance = candidate.get(
                    "importance"
                )

            else:
                skill_name = candidate
                category = None
                importance = None

            skill_embedding = EmbeddingService.embed(
                skill_name
            )

            score = SimilarityEngine.cosine_similarity(
                resume_embedding,
                skill_embedding,
            )

            if score >= cls.THRESHOLD:

                result = {
                    "skill": skill_name,
                    "similarity": score,
                    "match": True,
                    "level": SimilarityEngine.similarity_label(
                        score
                    ),
                }

                if category is not None:
                    result["category"] = category

                if importance is not None:
                    result["importance"] = importance

                results.append(result)

        return sorted(
            results,
            key=lambda x: x["similarity"],
            reverse=True,
        )