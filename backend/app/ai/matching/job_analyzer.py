import re

from sqlalchemy.orm import Session

from app.models.job_role import JobRole


class JobAnalyzer:
    """
    Analyze job description and detect:

    - Role
    - Required Skills
    - Keywords
    """

    @staticmethod
    def analyze(
        db: Session,
        job_description: str,
    ) -> dict:

        if not job_description:

            return {
                "role": None,
                "role_id": None,
                "required_skills": [],
                "keywords": [],
                "text": "",
            }

        text = job_description.lower()

        tokens = set(
            re.findall(
                r"\b[a-zA-Z][a-zA-Z0-9+#.-]*\b",
                text,
            )
        )

        roles = (
            db.query(JobRole)
            .all()
        )

        best_role = None
        best_score = -1

        for role in roles:

            score = 0

            for role_skill in role.skills:

                skill = role_skill.skill

                names = {
                    skill.name.lower(),
                }

                for alias in skill.aliases:
                    names.add(
                        alias.alias.lower()
                    )

                for name in names:
                    if name in tokens:
                        score += role_skill.importance
                        break

            if score > best_score:

                best_score = score
                best_role = role

        detected_role = None
        detected_role_id = None
        required_skills = []

        if best_role:

            detected_role = best_role.name
            detected_role_id = best_role.id

            for role_skill in best_role.skills:

                skill = role_skill.skill

                names = {
                    skill.name.lower(),
                }

                for alias in skill.aliases:
                    names.add(
                        alias.alias.lower()
                    )

                for name in names:
                    if name in tokens:
                        required_skills.append(
                            skill.name
                        )
                        break

                        return {

            "role": detected_role,

            "role_id": detected_role_id,

            "required_skills": sorted(
                set(required_skills)
            ),

            "keywords": sorted(
                tokens
            ),

            "text": job_description,

        }