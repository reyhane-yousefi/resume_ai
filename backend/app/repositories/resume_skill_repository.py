from sqlalchemy.orm import Session

from app.models.resume_skill import ResumeSkill


class ResumeSkillRepository:

    def init(self, db: Session):
        self.db = db

    def create(
        self,
        resume_id: int,
        skill_id: int,
        confidence: float,
        evidence: str | None,
    ) -> ResumeSkill:

        resume_skill = ResumeSkill(
            resume_id=resume_id,
            skill_id=skill_id,
            confidence=confidence,
            evidence=evidence,
        )

        self.db.add(resume_skill)
        self.db.flush()

        return resume_skill

    def bulk_create(
        self,
        items: list[ResumeSkill],
    ) -> None:

        self.db.add_all(items)
        self.db.flush()

    def commit(self) -> None:
        self.db.commit()