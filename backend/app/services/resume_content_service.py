from sqlalchemy.orm import Session

from app.repositories.resume_content_repository import (
    ResumeContentRepository,
)


class ResumeContentService:

    @staticmethod
    def save(
        db: Session,
        resume_id: int,
        text: str,
    ):

        content = ResumeContentRepository.get_by_resume_id(
            db,
            resume_id,
        )

        if content:

            return ResumeContentRepository.update_text(
                db,
                content,
                text,
            )

        return ResumeContentRepository.create(
            db,
            resume_id,
            text,
        )

    @staticmethod
    def get_text(
        db: Session,
        resume_id: int,
    ) -> str | None:

        content = ResumeContentRepository.get_by_resume_id(
            db,
            resume_id,
        )

        if content:
            return content.text

        return None