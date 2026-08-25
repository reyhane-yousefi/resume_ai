from sqlalchemy.orm import Session

from app.models.job_category import JobCategory
from app.seed.loader import DataLoader


def seed_categories(
    db: Session,
) -> int:

    data = DataLoader.load(
        "domains.json"
    )

    created = 0

    for item in data:

        exists = (
            db.query(JobCategory)
            .filter(
                JobCategory.slug == item["id"]
            )
            .first()
        )

        if exists:
            continue

        db.add(
            JobCategory(
                slug=item["id"],
                name=item["name"],
                description=item.get(
                    "description"
                ),
            )
        )

        created += 1

    return created