from sqlalchemy.orm import Session

from app.models.job_role import JobRole
from app.models.role_skill import RoleSkill
from app.models.skill import Skill

from app.seed.loader import DataLoader


def seed_role_skills(
    db: Session,
) -> int:

    data = DataLoader.load(
        "role_skills.json"
    )

    created = 0

    for item in data:

        role = (
            db.query(JobRole)
            .filter(
                JobRole.slug == item["role"]
            )
            .first()
        )

        if role is None:
            continue

        skill = (
            db.query(Skill)
            .filter(
                Skill.slug == item["skill"]
            )
            .first()
        )

        if skill is None:
            continue

        exists = (
            db.query(RoleSkill)
            .filter(
                RoleSkill.role_id == role.id,
                RoleSkill.skill_id == skill.id,
            )
            .first()
        )

        if exists:
            continue

        db.add(
            RoleSkill(
                role_id=role.id,
                skill_id=skill.id,
                importance=item.get(
                    "importance",
                    1.0,
                ),
            )
        )

        created += 1

    return created