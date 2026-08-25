from typing import Any

from pydantic import BaseModel


class AnalysisResponse(BaseModel):

    id: int

    resume_id: int

    model_name: str

    status: str

    score: float | None

    grade: str | None

    analysis_json: dict[str, Any] | None

    class Config:
        from_attributes = True