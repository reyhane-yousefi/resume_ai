from sqlalchemy.orm import Session

from app.models.job_category import JobCategory
from app.models.job_role import JobRole
from app.seed.loader import DataLoader


def seed_roles(
    db: Session,
) -> int:

    data = DataLoader.load(
        "roles.json"
    )

    created = 0

    for item in data:

        category = (
            db.query(JobCategory)
            .filter(
                JobCategory.slug == item["category"]
            )
            .first()
        )

        if category is None:
            continue

        exists = (
            db.query(JobRole)
            .filter(
                JobRole.slug == item["slug"]
            )
            .first()
        )

        if exists:
            continue

        db.add(
            JobRole(
                slug=item["slug"],
                name=item["name"],
                description=item.get(
                    "description"
                ),
                category_slug=category.slug,
            )
        )

        created += 1

    return created