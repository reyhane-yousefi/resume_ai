from datetime import datetime, timedelta, timezone

from sqlalchemy.orm import Session

from app.core.constants import AnalysisStatus
from app.models.resume_analysis import ResumeAnalysis


class AnalysisCleanupService:

    @staticmethod
    def cleanup(
        db: Session,
        timeout_minutes: int = 10,
    ) -> int:

        deadline = (
            datetime.now(timezone.utc)
            - timedelta(minutes=timeout_minutes)
        )

        analyses = (
            db.query(ResumeAnalysis)
            .filter(
                ResumeAnalysis.status == AnalysisStatus.PROCESSING,
                ResumeAnalysis.created_at < deadline,
            )
            .all()
        )

        for analysis in analyses:

            analysis.status = AnalysisStatus.FAILED
            analysis.error_message = "Analysis timeout"

        db.commit()

        return len(analyses)