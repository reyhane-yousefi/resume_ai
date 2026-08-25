from sqlalchemy.orm import Session

from app.models.resume import Resume


class ResumeRepository:

    @staticmethod
    def create(
        db: Session,
        user_id: int,
        title: str,
        summary: str | None = None,
        file_path: str | None = None,
        job_role_id: int | None = None,
    ) -> Resume:

        resume = Resume(
            user_id=user_id,
            title=title,
            summary=summary,
            file_path=file_path,
            job_role_id=job_role_id,
        )

        db.add(resume)

        db.commit()

        db.refresh(resume)

        return resume

    @staticmethod
    def get_all_by_user(
        db: Session,
        user_id: int,
    ) -> list[Resume]:

        return (
            db.query(Resume)
            .filter(
                Resume.user_id == user_id,
            )
            .all()
        )

    @staticmethod
    def get_by_id(
        db: Session,
        resume_id: int,
        user_id: int,
    ) -> Resume | None:

        return (
            db.query(Resume)
            .filter(
                Resume.id == resume_id,
                Resume.user_id == user_id,
            )
            .first()
        )

    @staticmethod
    def delete(
        db: Session,
        resume: Resume,
    ):

        db.delete(resume)

        db.commit()