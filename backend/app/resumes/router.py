from fastapi import (
    APIRouter,
    Depends,
    UploadFile,
    File,
    Form,
    HTTPException,
    status,
)

from sqlalchemy.orm import Session

from app.auth.dependencies import get_current_user
from app.db.session import get_db

from app.models.user import User
from app.models.job_role import JobRole

from app.repositories.resume_repository import ResumeRepository

from app.services.file_storage import FileStorageService
from app.services.resume_ai_service import ResumeAIService

from app.schemas.resume import ResumeResponse
from app.schemas.resume_analysis import ResumeAnalysisResponse

from app.models.resume_analysis import ResumeAnalysis
from app.services.analysis_cleanup_service import AnalysisCleanupService
from app.core.constants import AnalysisStatus

router = APIRouter(
    prefix="/resumes",
    tags=["Resumes"],
)


@router.post(
    "/upload",
    response_model=ResumeResponse,
    status_code=status.HTTP_201_CREATED,
)
def upload_resume(

    title: str = Form(...),

    summary: str | None = Form(None),

    job_role_id: int | None = Form(None),

    file: UploadFile = File(...),

    db: Session = Depends(get_db),

    current_user: User = Depends(get_current_user),

):

    if job_role_id == 0:
        job_role_id = None


    if job_role_id is None:

        default_role = (
            db.query(JobRole)
            .order_by(
                JobRole.id.asc()
            )
            .first()
        )

        if not default_role:

            raise HTTPException(
                status_code=400,
                detail=(
                    "No job roles available. "
                    "Please seed job roles first."
                ),
            )

        job_role_id = default_role.id


    job_role = (
        db.query(JobRole)
        .filter(
            JobRole.id == job_role_id
        )
        .first()
    )


    if not job_role:

        raise HTTPException(
            status_code=400,
            detail="Invalid job role.",
        )


    file_path = FileStorageService.save_resume(
        file,
    )


    resume = ResumeRepository.create(
        db=db,
        user_id=current_user.id,
        title=title,
        summary=summary,
        file_path=file_path,
        job_role_id=job_role.id,
    )


    ResumeAIService.analyze_resume(
        db=db,
        resume=resume,
    )


    return resume

@router.get(
    "",
    response_model=list[ResumeResponse],
)
def get_my_resumes(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return ResumeRepository.get_all_by_user(
        db=db,
        user_id=current_user.id,
    )

@router.delete(
    "/{resume_id}",
)
def delete_resume(
    resume_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    resume = ResumeRepository.get_by_id(
        db=db,
        resume_id=resume_id,
        user_id=current_user.id,
    )

    if not resume:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Resume not found.",
        )

    try:
        FileStorageService.delete_resume(
            resume.file_path
        )
    except Exception:
        pass

    db.delete(resume)
    db.commit()

    return {
        "message": "Resume deleted successfully.",
        "resume_id": resume_id,
    }

@router.get(
    "/{resume_id}/analysis",
    response_model=ResumeAnalysisResponse,
)
def get_resume_analysis(

    resume_id: int,

    db: Session = Depends(get_db),

    current_user: User = Depends(get_current_user),

):

    resume = ResumeRepository.get_by_id(
        db=db,
        resume_id=resume_id,
        user_id=current_user.id,
    )


    if not resume:

        raise HTTPException(
            status_code=404,
            detail="Resume not found.",
        )


    if not resume.analyses:

        raise HTTPException(
            status_code=404,
            detail="Analysis not found.",
        )


    return resume.analyses[-1]


@router.get(
    "/{resume_id}/analysis/status",
)
def get_analysis_status(

    resume_id: int,

    db: Session = Depends(get_db),

    current_user: User = Depends(get_current_user),

):

    resume = ResumeRepository.get_by_id(
        db=db,
        resume_id=resume_id,
        user_id=current_user.id,
    )


    if not resume:

        raise HTTPException(
            status_code=404,
            detail="Resume not found.",
        )


    if not resume.analyses:

        raise HTTPException(
            status_code=404,
            detail="Analysis not found.",
        )


    analysis = resume.analyses[-1]


    return {
        "resume_id": resume.id,
        "analysis_id": analysis.id,
        "status": analysis.status,
        "score": analysis.score,
        "grade": analysis.grade,
        "error_message": analysis.error_message,
    }

@router.post(
    "/analysis/cleanup",
)
def cleanup_analysis(

    db: Session = Depends(get_db),

    current_user: User = Depends(get_current_user),

):

    cleaned = AnalysisCleanupService.cleanup(db)

    return {
        "cleaned": cleaned,
    }

@router.post(
    "/{resume_id}/retry-analysis",
    response_model=ResumeAnalysisResponse,
)
def retry_analysis(

    resume_id: int,

    db: Session = Depends(get_db),

    current_user: User = Depends(
        get_current_user,
    ),

):

    resume = ResumeRepository.get_by_id(
        db=db,
        resume_id=resume_id,
        user_id=current_user.id,
    )


    if not resume:

        raise HTTPException(
            status_code=404,
            detail="Resume not found.",
        )


    latest_analysis = None


    if resume.analyses:

        latest_analysis = resume.analyses[-1]


    if latest_analysis:

        if latest_analysis.status == AnalysisStatus.COMPLETED:

            raise HTTPException(
                status_code=400,
                detail="Analysis already completed.",
            )


    analysis = ResumeAIService.analyze_resume(
        db=db,
        resume=resume,
    )


    return analysis