from sqlalchemy.orm import Session

from app.repositories.skill_repository import SkillRepository


class SkillProvider:

    @staticmethod
    def get_skills(
        db: Session,
    ):

        repository = SkillRepository(db)

        return repository.get_all()