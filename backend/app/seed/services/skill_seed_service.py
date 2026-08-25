from sqlalchemy.orm import Session

from app.models.skill import Skill
from app.seed.loader import DataLoader


class SkillSeedService:

    @staticmethod
    def seed(db: Session):

        skills_created = 0


        skill_files = [
            "skills/technology/software/backend.json",
            "skills/technology/software/frontend.json",
            "skills/technology/software/fullstack.json",
            "skills/technology/software/mobile.json",
            "skills/technology/software/desktop.json",

            "skills/technology/ai_data/data_science.json",
            "skills/technology/ai_data/machine_learning.json",
            "skills/technology/ai_data/data_engineering.json",
            "skills/technology/ai_data/data_analysis.json",

            "skills/technology/infrastructure/devops.json",
            "skills/technology/infrastructure/cloud.json",
            "skills/technology/infrastructure/networking.json",
            "skills/technology/infrastructure/cybersecurity.json",

            "skills/technology/qa/qa.json",

            "skills/technology/design/uiux.json",
            "skills/technology/design/graphic_design.json",

            "skills/engineering/mechanical.json",
            "skills/engineering/civil.json",
            "skills/engineering/electrical.json",
            "skills/engineering/industrial.json",
            "skills/engineering/chemical.json",
            "skills/engineering/computer.json",
            "skills/engineering/architecture.json",

            "skills/business/accounting.json",
            "skills/business/finance.json",
            "skills/business/marketing.json",
            "skills/business/sales.json",
            "skills/business/hr.json",
            "skills/business/management.json",

            "skills/healthcare/medicine.json",
            "skills/healthcare/pharmacy.json",
            "skills/healthcare/nursing.json",
            "skills/healthcare/dentistry.json",
            "skills/healthcare/laboratory.json",
        ]


        for file in skill_files:

            skills = DataLoader.load(file)


            for item in skills:

                exists = (
                    db.query(Skill)
                    .filter(
                        Skill.name == item["name"]
                    )
                    .first()
                )


                if exists:
                    continue


                skill = Skill(
                    name=item["name"],
                    category=item.get("category"),
                    subcategory=item.get("subcategory"),
                    description=item.get("description"),
                    weight=item.get(
                        "weight",
                        1.0
                    ),
                )


                db.add(skill)

                skills_created += 1


        db.commit()


        return {
            "skills_created": skills_created
        }