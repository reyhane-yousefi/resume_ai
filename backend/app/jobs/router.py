from fastapi import (
    APIRouter,
    Depends,
    HTTPException,
    status,
)

from sqlalchemy.orm import Session

from app.auth.dependencies import get_current_user
from app.db.session import get_db

from app.models.user import User

from app.schemas.job import (
    JobCreateRequest,
    JobResponse,
)

from app.schemas.job_match import (
    JobMatchRequest,
    JobMatchResponse,
)

from app.services.job_service import JobService
from app.services.job_matching_service import JobMatchingService
from app.models.job import Job
from app.models.job_match import JobMatch
from app.models.resume import Resume

router = APIRouter(
    prefix="/jobs",
    tags=["Jobs"],
)


@router.post(
    "",
    response_model=JobResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_job(
    request: JobCreateRequest,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    try:
        return JobService.create_from_url(
            db=db,
            user_id=current_user.id,
            url=request.url,
        )

    except ValueError as exc:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(exc),
        )

@router.post(
    "/match/{resume_id}",
    response_model=JobMatchResponse,
)
def match_resume_with_job(
    resume_id: int,
    request: JobMatchRequest,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    try:
        return JobMatchingService.match_resume(
            db=db,
            resume_id=resume_id,
            user_id=current_user.id,
            job_url=request.job_url,
        )

    except ValueError as exc:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(exc),
        )
    
@router.get(
    "/match/{job_match_id}",
    response_model=JobMatchResponse,
)
def get_job_match(
    job_match_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    job_match = (
        db.query(JobMatch)
        .join(
            Resume,
            Resume.id == JobMatch.resume_id,
        )
        .filter(
            JobMatch.id == job_match_id,
            Resume.user_id == current_user.id,
        )
        .first()
    )

    if job_match is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Job match not found.",
        )

    return job_match