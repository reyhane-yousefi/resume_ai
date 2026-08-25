import re
from collections import Counter

from sqlalchemy.orm import Session

from app.ai.skills.skill_provider import SkillProvider


class KeywordAnalyzer:
    """
    Analyzes resume keywords.

    Responsibilities:
    - Extract known keywords
    - Calculate keyword density
    - Calculate keyword diversity

    ATS rules stay outside this class.
    """


    @staticmethod
    def get_all_keywords(
        db: Session,
    ) -> list[str]:

        skills = SkillProvider.get_skills(
            db=db,
        )

        keywords = []

        for skill in skills:

            keywords.append(
                skill.name
            )

            for alias in skill.aliases:

                keywords.append(
                    alias.alias
                )

        return sorted(
            set(keywords)
        )


    @classmethod
    def analyze(
        cls,
        db: Session,
        text: str,
    ) -> dict:

        if not text:

            return {
                "total_keywords": 0,
                "unique_keywords": 0,
                "density": 0,
                "diversity": 0,
                "quality": 0,
                "top_keywords": [],
            }


        text_lower = text.lower()


        keywords = cls.get_all_keywords(
            db=db,
        )


        counter = Counter()


        for keyword in keywords:

            keyword_lower = keyword.lower()


            if keyword_lower == "c":

                pattern = (
                    r"(?<![A-Za-z0-9@._#+-])"
                    r"c"
                    r"(?![A-Za-z0-9@._#+-])"
                )

            else:

                pattern = (
                    rf"\b{re.escape(keyword_lower)}\b"
                )


            count = len(
                re.findall(
                    pattern,
                    text_lower,
                )
            )


            if count:

                counter[keyword] = count


        total_keywords = sum(
            counter.values()
        )

        unique_keywords = len(
            counter
        )


        words = max(
            len(
                re.findall(
                    r"\w+",
                    text,
                )
            ),
            1,
        )


        density = round(
            total_keywords / words * 100,
            2,
        )


        diversity = round(
            unique_keywords /
            max(
                total_keywords,
                1,
            ),
            2,
        )


        quality = round(
            (
                density * 6
                +
                diversity * 40
            ),
            1,
        )


        return {

            "total_keywords": total_keywords,

            "unique_keywords": unique_keywords,

            "density": density,

            "diversity": diversity,

            "quality": min(
                quality,
                100,
            ),

            "top_keywords": counter.most_common(
                10
            ),
        }