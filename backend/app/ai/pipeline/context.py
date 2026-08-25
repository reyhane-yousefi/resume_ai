from dataclasses import dataclass

from sqlalchemy.orm import Session


@dataclass
class ResumeAIContext:

    resume_id: int
    resume_text: str
    job_role: str
    db: Session