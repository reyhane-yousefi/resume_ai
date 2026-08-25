from app.seed.database import SessionLocal

from app.seed.seed_categories import seed_categories
from app.seed.seed_roles import seed_roles
from app.seed.seed_skills import seed_skills
from app.seed.seed_role_skills import seed_role_skills


def seed():

    print()

    print("=" * 60)

    print("Resume AI Database Seeder")

    print("=" * 60)

    print()

    created = {}

    with SessionLocal.begin() as db:

        created["Categories"] = seed_categories(db)

        created["Roles"] = seed_roles(db)

        created["Skills"] = seed_skills(db)

        created["Role Skills"] = seed_role_skills(db)

    print()

    print("-" * 60)

    for name, count in created.items():

        print(
            f"{name:<20}: {count}"
        )

    print("-" * 60)

    print()

    print("Database seeded successfully.")

    print()


if __name__ == "__main__":

    seed()