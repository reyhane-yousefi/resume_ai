from app.ai.semantic.similarity import SimilarityEngine
from app.ai.semantic.embedding_service import EmbeddingService

import re

class MatchingEngine:

    SKILL_WEIGHT = 0.50
    KEYWORD_WEIGHT = 0.20
    SEMANTIC_WEIGHT = 0.30


    @staticmethod
    def match(
        resume_text: str,
        job_data: dict,
    ) -> dict:


        resume_lower = resume_text.lower()

        
        resume_words = set(
            re.findall(
                r"\b[a-zA-Z0-9+#]+\b",
                resume_lower,
            )
        )


        required_skills = job_data.get(
            "required_skills",
            [],
        )


        matched_skills = []
        missing_skills = []


        for skill in required_skills:

            name = (
                skill.get("name")
                or skill.get("skill")
                or ""
            )

            importance = (
                skill.get("importance")
                or skill.get("confidence")
                or 0
            )


            similarity = SimilarityEngine.similarity(
                name,
                resume_text,
            )

            exact_match = (
                name.lower() in resume_words
            )

            item = {
                "name": name,
                "importance": importance,
            }

            if (
                exact_match
                or similarity >= 0.75
            ):
                matched_skills.append(
                    item
                )

            else:
                missing_skills.append(
                    item
                )


        total_importance = sum(
            (
                skill.get("importance")
                or skill.get("confidence")
                or 0
            )
            for skill in required_skills
        )

        matched_importance = sum(
            (
                skill.get("importance")
                or skill.get("confidence")
                or 0
            )
            for skill in matched_skills
        )

        if total_importance > 0:
            skill_score = round(
                (
                    matched_importance
                    /
                    total_importance
                )
                * 100
            )
        else:
            skill_score = 0


        job_keywords = set(
            job_data.get(
                "keywords",
                [],
            )
        )


        keyword_score = round(
            len(
                resume_words & job_keywords
            )
            /
            max(
                len(job_keywords),
                1,
            )
            * 100
        )


        resume_embedding = EmbeddingService.embed(
            resume_text
        )

        job_embedding = EmbeddingService.embed(
            job_data.get(
                "text",
                "",
            )
        )

        semantic_score = round(
            SimilarityEngine.cosine_similarity(
                resume_embedding,
                job_embedding,
            )
            * 100
        )

        overall_score = round(
            skill_score * MatchingEngine.SKILL_WEIGHT
            +
            keyword_score * MatchingEngine.KEYWORD_WEIGHT
            +
            semantic_score * MatchingEngine.SEMANTIC_WEIGHT
        )


        return {
            "overall_score": overall_score,
            "skill_score": skill_score,
            "keyword_score": keyword_score,
            "semantic_score": semantic_score,
            "matched_skills": matched_skills,
            "missing_skills": missing_skills,
            "extra_skills": [],
        }