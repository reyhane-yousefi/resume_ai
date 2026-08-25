from sqlalchemy.orm import Session

from app.models.resume_analysis import ResumeAnalysis


class ResumeAnalysisRepository:


    @staticmethod
    def create(
        *,
        db: Session,
        resume_id: int,
        model_name: str,
        status: str,
        analysis_json: dict | None = None,
        score: float | None = None,
        grade: str | None = None,
        error_message: str | None = None,
    ) -> ResumeAnalysis:

        analysis = ResumeAnalysis(
            resume_id=resume_id,
            model_name=model_name,
            status=status,
            analysis_json=analysis_json,
            score=score,
            grade=grade,
            error_message=error_message,
        )

        db.add(analysis)

        db.commit()

        db.refresh(analysis)

        return analysis