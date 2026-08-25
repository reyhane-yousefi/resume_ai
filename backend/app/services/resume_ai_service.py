from sqlalchemy.orm import Session

from app.ai.reader.reader_service import ReaderService
from app.ai.pipeline.context import ResumeAIContext
from app.ai.pipeline.pipeline import Pipeline

from app.core.constants import AnalysisStatus

from app.models.resume import Resume
from app.models.resume_analysis import ResumeAnalysis
from app.models.job_role import JobRole

from app.services.resume_content_service import (
    ResumeContentService,
)


class ResumeAIService:

    @staticmethod
    def analyze_resume(
        db: Session,
        resume: Resume,
    ) -> ResumeAnalysis:

        analysis = ResumeAnalysis(
            resume_id=resume.id,
            model_name="resume-ai-v1",
            status=AnalysisStatus.PROCESSING,
        )

        db.add(analysis)
        db.commit()
        db.refresh(analysis)

        text = ResumeContentService.get_text(
            db=db,
            resume_id=resume.id,
        )

        if text is None:

            text = ReaderService.extract_text(
                resume.file_path,
            )

            ResumeContentService.save(
                db=db,
                resume_id=resume.id,
                text=text,
            )

        job_role = ""

        if resume.job_role_id is not None:

            role = (
                db.query(JobRole)
                .filter(
                    JobRole.id == resume.job_role_id,
                )
                .first()
            )

            if role is not None:
                job_role = role.name

        context = ResumeAIContext(
            db=db,
            resume_id=resume.id,
            resume_text=text,
            job_role=job_role,
        )

        result = Pipeline.run(
            db=db,
            context=context,
        )

        analysis.analysis_json = result.rule_engine

        analysis.score = float(
            result.score
        )

        analysis.grade = str(
            result.grade
        )

        analysis.status = AnalysisStatus.COMPLETED
        analysis.error_message = None

        db.commit()
        db.refresh(analysis)

        return analysis