from sqlalchemy.orm import Session

from app.ai.experience.experience_extractor import ExperienceExtractor
from app.ai.experience.experience_repository import ExperienceRepository
from app.ai.experience.experience_scorer import ExperienceScorer

from app.ai.semantic.alias_matcher import AliasMatcher
from app.ai.experience.evidence_ranker import EvidenceRanker


class ExperienceAnalyzer:
    """
    AI layer for analyzing resume experience quality.
    """


    @classmethod
    def analyze(
        cls,
        db: Session,
        text: str,
    ) -> dict:


        sentences = ExperienceExtractor.extract(
            text,
        )


        patterns = ExperienceRepository.get_patterns(
            db=db,
        )


        matches = []


        for sentence in sentences:

            sentence_lower = sentence.lower()


            for pattern in patterns:

                keywords = pattern.keywords


                for keyword in keywords:

                    if AliasMatcher.match(
                        keyword,
                        sentence,
                    ):

                        matches.append(
                            {
                                "sentence": sentence,
                                "pattern": pattern.name,
                                "keyword": keyword,
                                "category": pattern.category,
                                "importance": pattern.get(
                                    "importance",
                                    1,
                                ),
                            }
                        )

                        break

        

        for item in matches:

            score = 0

            score += item.get(
                "importance",
                1,
            ) * 10

            sentence = item["sentence"].lower()

            score += min(
                len(sentence.split()),
                25,
            )

            item["rank_score"] = score

        
        matches = EvidenceRanker.rank(
            matches,
        )

        return {

            "score": score["score"],

            "level": score["level"],

            "experience_strength": (
                "strong"
                if score["score"] >= 80
                else "medium"
                if score["score"] >= 60
                else "weak"
            ),

            "total_sentences": len(sentences),

            "evidence_count": len(matches),

            "top_evidences": matches[:5],

            "evidences": matches,

        }       