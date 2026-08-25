from fastapi import HTTPException
from sqlalchemy.orm import Session

from app.services.job_url_service import JobURLService
from app.models.job import Job


class JobService:

    @staticmethod
    def create_from_url(
        db: Session,
        url: str,
    ) -> Job:

        existing_job = (
            db.query(Job)
            .filter(
                Job.url == url,
            )
            .first()
        )

        if existing_job:
            return existing_job

        try:
            job_data = JobURLService.read(url)
        except Exception as exc:
            raise HTTPException(
                status_code=400,
                detail=(
                    "Could not read the job posting from the provided URL."
                ),
            ) from exc

        description = job_data.get("description")

        if not description:
            raise HTTPException(
                status_code=422,
                detail=(
                    "The job posting content could not be extracted."
                ),
            )

        job = Job(
            url=url,
            title=job_data.get("title"),
            company=job_data.get("company"),
            description=description,
        )

        db.add(job)
        db.commit()
        db.refresh(job)

        return job