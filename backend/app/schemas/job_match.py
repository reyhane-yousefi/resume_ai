from datetime import datetime
from typing import Any

from pydantic import BaseModel, ConfigDict


class JobMatchRequest(BaseModel):
    job_url: str

class JobMatchResponse(BaseModel):

    id: int

    resume_id: int

    job_id: int

    overall_score: float | None = None

    skill_score: float | None = None

    keyword_score: float | None = None

    semantic_score: float | None = None

    result_json: dict[str, Any] | None = None

    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(
        from_attributes=True,
    )