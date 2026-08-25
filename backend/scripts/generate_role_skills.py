import json
from pathlib import Path


BASE_PATH = (
    Path(__file__).resolve().parent.parent.parent
    / "data"
    / "v1"
)

SKILLS_PATH = BASE_PATH / "skills"
ROLES_PATH = BASE_PATH / "roles.json"
OUTPUT_PATH = BASE_PATH / "role_skills.json"


class RoleSkillGenerator:

    DEFAULT_IMPORTANCE = 1.0

    @classmethod
    def generate(cls):

        with open(
            ROLES_PATH,
            "r",
            encoding="utf-8",
        ) as file:

            roles = json.load(file)

        role_slugs = {
            role["slug"]
            for role in roles
        }

        role_skills = []

        for json_file in SKILLS_PATH.rglob("*.json"):

            role_slug = json_file.stem

            if role_slug not in role_slugs:
                continue

            with open(
                json_file,
                "r",
                encoding="utf-8",
            ) as file:

                skills = json.load(file)

            for skill in skills:

                role_skills.append(
                    {
                        "role": role_slug,
                        "skill": skill["slug"],
                        "required": skill.get(
                            "required",
                            True,
                        ),
                        "importance": skill.get(
                            "importance",
                            cls.DEFAULT_IMPORTANCE,
                        ),
                    }
                )

        role_skills.sort(
            key=lambda item: (
                item["role"],
                item["skill"],
            )
        )

        with open(
            OUTPUT_PATH,
            "w",
            encoding="utf-8",
        ) as file:

            json.dump(
                role_skills,
                file,
                indent=4,
                ensure_ascii=False,
            )

        print(
            f"Generated {len(role_skills)} role skills."
        )


if __name__ == "__main__":

    RoleSkillGenerator.generate()