from sqlalchemy.orm import Session

from app.models.resume import Resume

from app.repositories.resume_repository import ResumeRepository


class ResumeService:
    """
    Business logic for Resume operations.
    """

    @staticmethod
    def get_all(
        db: Session,
        user_id: int,
    ) -> list[Resume]:

        return ResumeRepository.get_all_by_user(
            db=db,
            user_id=user_id,
        )

    @staticmethod
    def get_by_id(
        db: Session,
        resume_id: int,
        user_id: int,
    ) -> Resume | None:

        return ResumeRepository.get_by_id(
            db=db,
            resume_id=resume_id,
            user_id=user_id,
        )

    @staticmethod
    def delete(
        db: Session,
        resume: Resume,
    ):

        ResumeRepository.delete(
            db=db,
            resume=resume,
        )