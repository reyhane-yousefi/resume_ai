from sqlalchemy.orm import Session

from app.models.resume import Resume


class ResumeRepository:

    @staticmethod
    def create(
        db: Session,
        user_id: int,
        title: str,
        summary: str | None = None,
    ):
        resume = Resume(
            user_id=user_id,
            title=title,
            summary=summary,
        )

        db.add(resume)
        db.commit()
        db.refresh(resume)

        return resume

    @staticmethod
    def get_all_by_user(
        db: Session,
        user_id: int,
    ):
        return (
            db.query(Resume)
            .filter(Resume.user_id == user_id)
            .all()
        )

    @staticmethod
    def get_by_id(
        db: Session,
        resume_id: int,
        user_id: int,
    ):
        return (
            db.query(Resume)
            .filter(
                Resume.id == resume_id,
                Resume.user_id == user_id,
            )
            .first()
        )

    @staticmethod
    def update_file_path(
        db: Session,
        resume: Resume,
        file_path: str,
    ):
        resume.file_path = file_path
        db.commit()
        db.refresh(resume)

        return resume

    @staticmethod
    def update_analysis(
        db: Session,
        resume: Resume,
        analysis: str,
    ):
        resume.analysis = analysis
        db.commit()
        db.refresh(resume)

        return resume

    @staticmethod
    def delete(
        db: Session,
        resume: Resume,
    ):
        db.delete(resume)
        db.commit()