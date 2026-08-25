from sqlalchemy.orm import Session

from app.ai.skills.cleaner import TextCleaner
from app.ai.skills.normalizer import TextNormalizer
from app.ai.skills.tokenizer import TextTokenizer
from app.ai.skills.matcher import SkillMatcher
from app.ai.skills.context import SkillContextAnalyzer

from app.ai.skills.skill_provider import SkillProvider


class SkillExtractor:
    """
    Extracts skills from resume text.

    Pipeline:

    Text
        ↓
    Cleaner
        ↓
    Database Skill Alias Normalizer
        ↓
    Tokenizer
        ↓
    Skill Matcher
        ↓
    Context Analyzer
    """

    @staticmethod
    def extract(
        db: Session,
        text: str,
    ) -> list[dict]:

        cleaned_text = TextCleaner.clean(
            text
        )


        normalized_text = TextNormalizer.normalize(
            db=db,
            text=cleaned_text,
        )


        tokens = TextTokenizer.tokenize(
            normalized_text
        )


        skill_objects = SkillProvider.get_skills(
            db=db,
        )


        skills = [
            {
                "id": skill.id,
                "skill": skill.name,
                "category": skill.category,
                "aliases": [
                    alias.alias
                    for alias in skill.aliases
                ],
            }
            for skill in skill_objects
        ]


        matched_skills = SkillMatcher.match(
            tokens=tokens,
            skills=skills,
        )


        results = []


        for skill in matched_skills:

            analyzed = SkillContextAnalyzer.analyze(
                text=text,
                skill=skill["skill"],
                base_confidence=skill["confidence"],
            )


            analyzed["category"] = skill["category"]


            results.append(
                analyzed
            )


        return results