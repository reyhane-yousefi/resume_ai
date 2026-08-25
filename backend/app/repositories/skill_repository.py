from sqlalchemy.orm import Session, joinedload

from app.models.skill import Skill


class SkillRepository:

    def __init__(
        self,
        db: Session,
    ):
        self.db = db


    def get_all(
        self,
    ) -> list[Skill]:

        return (
            self.db.query(Skill)
            .options(
                joinedload(
                    Skill.aliases
                ),
            )
            .filter(
                Skill.is_active.is_(True),
            )
            .all()
        )


    def get_by_id(
        self,
        skill_id: int,
    ) -> Skill | None:

        return (
            self.db.query(Skill)
            .filter(
                Skill.id == skill_id,
            )
            .first()
        )


    def get_by_name(
        self,
        name: str,
    ) -> Skill | None:

        return (
            self.db.query(Skill)
            .filter(
                Skill.name == name,
            )
            .first()
        )