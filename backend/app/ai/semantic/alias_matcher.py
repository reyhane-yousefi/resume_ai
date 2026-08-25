from sqlalchemy.orm import Session

from app.ai.semantic.similarity import SimilarityEngine
from app.models.skill import Skill


class AliasMatcher:
    """
    Matches skills with aliases stored in database.

    Uses database-driven semantic knowledge
    instead of hardcoded mappings.
    """

    THRESHOLD = 0.82


    @classmethod
    def match(
        cls,
        db: Session,
        keyword: str,
        sentence: str,
    ) -> bool:

        if not keyword or not sentence:
            return False


        keyword = keyword.lower().strip()
        sentence = sentence.lower()


        if keyword in sentence:
            return True


        skill = (
            db.query(Skill)
            .filter(
                Skill.name.ilike(keyword)
            )
            .first()
        )


        if not skill:
            return False


        for alias_obj in skill.aliases:

            alias = alias_obj.alias.lower().strip()


            if alias in sentence:
                return True


            for word in sentence.split():

                score = SimilarityEngine.similarity(
                    alias,
                    word,
                )

                if score >= cls.THRESHOLD:
                    return True


        return False