from sqlalchemy.orm import Session

from app.models.resume_content import ResumeContent


class ResumeContentRepository:

    @staticmethod
    def create(
        db: Session,
        resume_id: int,
        text: str,
    ) -> ResumeContent:

        content = ResumeContent(
            resume_id=resume_id,
            text=text,
        )

        db.add(content)
        db.commit()
        db.refresh(content)

        return content

    @staticmethod
    def get_by_resume_id(
        db: Session,
        resume_id: int,
    ) -> ResumeContent | None:

        return (
            db.query(ResumeContent)
            .filter(
                ResumeContent.resume_id == resume_id,
            )
            .first()
        )

    @staticmethod
    def update_text(
        db: Session,
        content: ResumeContent,
        text: str,
    ) -> ResumeContent:

        content.text = text

        db.commit()
        db.refresh(content)

        return content