from sqlalchemy.orm import Session

from app.seed.loader import DataLoader

from app.models.skill import (
    Skill,
    SkillAlias,
)


class SkillAliasSeedService:

    @staticmethod
    def seed(
        db: Session,
    ):

        data = DataLoader.load(
            "skill_aliases.json"
        )


        created = 0
        skipped = 0


        for item in data:

            skill = (
                db.query(Skill)
                .filter(
                    Skill.name == item["skill"]
                )
                .first()
            )


            if not skill:
                continue


            for alias in item["aliases"]:

                exists = (
                    db.query(SkillAlias)
                    .filter(
                        SkillAlias.alias == alias
                    )
                    .first()
                )


                if exists:
                    skipped += 1
                    continue


                skill_alias = SkillAlias(
                    alias=alias,
                    skill_id=skill.id,
                )


                db.add(skill_alias)

                created += 1


        db.commit()


        return {
            "created": created,
            "skipped": skipped,
            "total": created + skipped,
        }