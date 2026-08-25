from sqlalchemy.orm import Session

from app.models.job_role import JobRole


class RoleParser:
    """
    Detects job role from text using database roles
    and their related skills.
    """

    @staticmethod
    def parse(
        db: Session,
        text: str,
    ) -> dict:

        if not text:

            return {
                "role": None,
                "role_id": None,
                "confidence": 0.0,
            }


        text = text.lower()


        roles = (
            db.query(JobRole)
            .all()
        )


        best_role = None
        best_score = 0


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

                    if name in text:

                        score += role_skill.importance
                        break


            if score > best_score:

                best_score = score
                best_role = role



        if not best_role:

            return {
                "role": None,
                "role_id": None,
                "confidence": 0.0,
            }


        max_score = sum(
            role_skill.importance
            for role_skill in best_role.skills
        )


        confidence = 0.0

        if max_score > 0:

            confidence = round(
                (
                    best_score
                    /
                    max_score
                ),
                2,
            )


        return {

            "role": best_role.name,

            "role_id": best_role.id,

            "confidence": confidence,

        }