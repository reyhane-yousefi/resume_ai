import re

from sqlalchemy.orm import Session

from app.models.skill import SkillAlias


class TextNormalizer:

    @staticmethod
    def normalize(
        db: Session,
        text: str,
    ) -> str:

        if not text:
            return ""

        text = text.lower()

        text = text.replace("-", " ")

        aliases = (
            db.query(SkillAlias)
            .all()
        )

        for alias in sorted(
            aliases,
            key=lambda x: len(x.alias),
            reverse=True,
        ):

            text = re.sub(
                r"\b"
                + re.escape(alias.alias.lower())
                + r"\b",
                alias.skill.name.lower(),
                text,
            )

        text = re.sub(
            r"\s+",
            " ",
            text,
        )

        return text.strip()