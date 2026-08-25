from sqlalchemy.orm import Session

from app.models.job_role import JobRole
from app.models.role_skill import RoleSkill


class RoleSkillProvider:
    """
    Loads required skills for a job role.

    Database access is isolated here so
    analyzers stay independent from ORM logic.
    """

    @staticmethod
    def get_required_skills(
        *,
        db: Session,
        role: str,
    ) -> list[dict]:

        job_role = (
            db.query(JobRole)
            .filter(
                JobRole.name == role
            )
            .first()
        )

        if not job_role:
            return []

        role_skills = (
            db.query(RoleSkill)
            .filter(
                RoleSkill.role_id == job_role.id
            )
            .all()
        )

        return [
            {
                "skill": item.skill.name,
                "category": item.skill.category,
                "importance": item.importance,
            }
            for item in role_skills
        ]