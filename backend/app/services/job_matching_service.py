from fastapi import HTTPException
from sqlalchemy.orm import Session

from app.repositories.resume_repository import ResumeRepository
from app.services.resume_content_service import ResumeContentService
from app.services.job_url_service import JobURLService

from app.ai.job.parser import JobDescriptionParser
from app.ai.matching.matching_engine import MatchingEngine
from app.ai.matching.report_generator import ReportGenerator

from app.models.job import Job
from app.models.job_match import JobMatch

from app.ai.llm.resume_llm_analyzer import ResumeLLMAnalyzer
from app.ai.matching.job_analyzer import JobAnalyzer
from app.ai.skills.role_skill_provider import RoleSkillProvider


class JobMatchingService:

    @staticmethod
    def match_resume(
        db: Session,
        resume_id: int,
        user_id: int,
        job_url: str,
    ) -> JobMatch:

        resume = ResumeRepository.get_by_id(
            db=db,
            resume_id=resume_id,
            user_id=user_id,
        )

        if resume is None:
            raise HTTPException(
                status_code=404,
                detail="Resume not found.",
            )

        resume_text = ResumeContentService.get_text(
            db=db,
            resume_id=resume.id,
        )

        if not resume_text:
            raise HTTPException(
                status_code=404,
                detail="Resume content not found.",
            )

        # 1. Read job from URL

        try:
            job_data = JobURLService.fetch_job_description(
                job_url
            )

        except Exception as exc:
            raise HTTPException(
                status_code=400,
                detail=(
                    "Could not read the job posting from this URL. "
                    "Please make sure the URL is public and accessible."
                ),
            ) from exc

        job_description = job_data["description"]

        # 2. Parse job description

        parsed_job = JobDescriptionParser.parse(
            db=db,
            text=job_description,
        )

        role_name = (
            parsed_job.get("role", {}).get("role")
            if isinstance(parsed_job.get("role"), dict)
            else parsed_job.get("role")
        )

        required_skills = []

        if role_name:
            required_skills = RoleSkillProvider.get_required_skills(
                db=db,
                role=role_name,
            )

        parsed_job["required_skills"] = required_skills

        job_analysis = JobAnalyzer.analyze(
            db=db,
            job_description=job_description,
        )

        parsed_job["keywords"] = job_analysis.get(
            "keywords",
            [],
        )

        # 3. Find existing Job or create new one

        job = (
            db.query(Job)
            .filter(
                Job.url == job_url,
            )
            .first()
        )

        if job is None:

            job = Job(
                url=job_url,
                title=job_data.get("title"),
                company=job_data.get("company"),
                description=job_description,
            )

            db.add(job)
            db.commit()
            db.refresh(job)

        else:

            job.title = (
                job_data.get("title")
                or job.title
            )

            job.company = (
                job_data.get("company")
                or job.company
            )

            job.description = job_description

            db.commit()
            db.refresh(job)

        # 4. Match resume against job

        match_result = MatchingEngine.match(
            resume_text=resume_text,
            job_data={
                **parsed_job,
                "text": job_description,
                "keywords": parsed_job.get("keywords", []),
            },
        )

        # 5. Generate report

        report = ReportGenerator.generate(
            result=match_result,
        )

        llm_analysis = ResumeLLMAnalyzer.analyze(
            resume_text=resume_text,
            job_role=parsed_job.get("role") or "",
            rule_engine_result=report,
        )

        # 6. Create JobMatch

        matching_data = report

        job_match = JobMatch(
            resume_id=resume.id,
            job_id=job.id,

            overall_score=matching_data.get(
                "overall_score"
            ),
            skill_score=matching_data.get(
                "skill_score"
            ),

            keyword_score=matching_data.get(
                "keyword_score"
            ),

            semantic_score=matching_data.get(
                "semantic_score"
            ),

            result_json={
                "job": {
                    "id": job.id,
                    "url": job.url,
                    "title": job.title,
                    "company": job.company,
                },
                "job_analysis": parsed_job,
                "matching": matching_data,
                "llm": llm_analysis,
            },
        )

        db.add(job_match)
        db.commit()
        db.refresh(job_match)

        return job_match