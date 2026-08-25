from sqlalchemy.orm import Session

from app.models.skill import Skill
from app.seed.loader import DataLoader


def seed_skills(
    db: Session,
) -> int:

    data = DataLoader.load(
        "skills.json"
    )

    created = 0

    for item in data:

        exists = (
            db.query(Skill)
            .filter(
                Skill.slug == item["slug"]
            )
            .first()
        )

        if exists:
            continue

        db.add(
            Skill(
                slug=item["id"],
                name=item["name"],
                category=item["category"],
                subcategory=item.get(
                    "subcategory"
                ),
                description=item.get(
                    "description"
                ),
                weight=item.get(
                    "weight",
                    1.0,
                ),
                is_active=item.get(
                    "is_active",
                    True,
                ),
            )
        )

        created += 1

    return created