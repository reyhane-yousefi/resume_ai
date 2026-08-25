from sqlalchemy.orm import Session

from app.ai.nlp.similarity_engine import SimilarityEngine

from app.models.job_role import JobRole
from app.models.role_skill import RoleSkill


class RoleAnalyzer:

    MATCH_THRESHOLD = 0.80


    @classmethod
    def analyze(
        cls,
        db: Session,
        text: str,
        role: str | None = None,
    ) -> dict:

        if not role or not text:
            return cls.empty_result()


        job_role = (
            db.query(JobRole)
            .filter(
                JobRole.name == role
            )
            .first()
        )


        if not job_role:
            return cls.empty_result()


        role_skills = (
            db.query(RoleSkill)
            .filter(
                RoleSkill.role_id == job_role.id
            )
            .all()
        )


        if not role_skills:
            return cls.empty_result()


        text_lower = text.lower()


        matched = []
        missing = []

        earned = 0
        total = 0


        words = text_lower.split()


        for role_skill in role_skills:

            skill = role_skill.skill

            total += role_skill.importance


            candidates = [
                skill.name
            ]

            candidates.extend(
                alias.alias
                for alias in skill.aliases
            )


            found = False


            for candidate in candidates:

                candidate_lower = (
                    candidate.lower()
                )


                if candidate_lower in text_lower:
                    found = True
                    break


                _, score = SimilarityEngine.best_match(
                    candidate_lower,
                    words,
                )


                if score >= cls.MATCH_THRESHOLD:
                    found = True
                    break


            if found:

                matched.append(
                    skill.name
                )

                earned += role_skill.importance

            else:

                missing.append(
                    skill.name
                )


        coverage = (
            earned / total
            if total
            else 0
        )


        return {

            "score": round(
                coverage * 100
            ),

            "coverage": round(
                coverage,
                2,
            ),

            "matched_skills": sorted(
                matched
            ),

            "missing_skills": sorted(
                missing
            ),

            "matched_count": len(
                matched
            ),

            "required_count": len(
                role_skills
            ),

        }


    @staticmethod
    def empty_result():

        return {
            "score": 0,
            "coverage": 0,
            "matched_skills": [],
            "missing_skills": [],
            "matched_count": 0,
            "required_count": 0,
        }