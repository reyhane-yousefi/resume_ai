from sqlalchemy.orm import Session

from app.core.constants import AnalysisStatus
from app.models.resume import Resume
from app.models.resume_analysis import ResumeAnalysis


class DashboardService:

    @staticmethod
    def get_dashboard(
        db: Session,
        user_id: int,
    ) -> dict:

        resumes = (
            db.query(Resume)
            .filter(
                Resume.user_id == user_id,
            )
            .all()
        )

        total_resumes = len(resumes)

        completed = 0
        scores = []
        resume_items = []

        for resume in resumes:

            latest_analysis = (
                db.query(ResumeAnalysis)
                .filter(
                    ResumeAnalysis.resume_id == resume.id,
                )
                .order_by(
                    ResumeAnalysis.created_at.desc(),
                )
                .first()
            )

            score = None
            grade = None
            status = None

            if latest_analysis:

                status = latest_analysis.status

                if status == AnalysisStatus.COMPLETED:

                    completed += 1

                    score = latest_analysis.score
                    grade = latest_analysis.grade

                    if score is not None:
                        scores.append(score)

            resume_items.append(
                {
                    "id": resume.id,
                    "title": resume.title,
                    "score": score,
                    "grade": grade,
                    "status": status,
                    "created_at": resume.created_at,
                }
            )

        average_score = (
            round(sum(scores) / len(scores), 2)
            if scores
            else 0
        )

        return {
            "total_resumes": total_resumes,
            "completed_analyses": completed,
            "average_score": average_score,
            "resumes": resume_items,
        }