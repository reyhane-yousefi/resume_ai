from fastapi import APIRouter
from fastapi import Depends
from fastapi import HTTPException
from sqlalchemy.orm import Session

from app.db.session import get_db

from app.auth.dependencies import get_current_user

from app.models.user import User
from app.models.resume import Resume

from app.services.resume_ai_service import ResumeAIService

from app.schemas.analysis import AnalysisResponse


router = APIRouter(
    prefix="/analysis",
    tags=["Analysis"],
)

@router.post(
    "/{resume_id}",
    response_model=AnalysisResponse,
)
def analyze_resume(
    resume_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):

    resume = (
        db.query(Resume)
        .filter(
            Resume.id == resume_id,
            Resume.user_id == current_user.id,
        )
        .first()
    )

    if resume is None:
        raise HTTPException(
            status_code=404,
            detail="Resume not found.",
        )

    return ResumeAIService.analyze_resume(
        db=db,
        resume=resume,
    )
@router.get(
    "/{resume_id}",
    response_model=AnalysisResponse,
)
def get_analysis(
    resume_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):

    resume = (
        db.query(Resume)
        .filter(
            Resume.id == resume_id,
            Resume.user_id == current_user.id,
        )
        .first()
    )

    if resume is None:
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