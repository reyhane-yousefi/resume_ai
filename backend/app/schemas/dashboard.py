from datetime import datetime

from pydantic import BaseModel, ConfigDict


class DashboardResumeItem(BaseModel):

    id: int

    title: str

    score: int | None = None

    grade: str | None = None

    status: str | None = None

    created_at: datetime


    model_config = ConfigDict(
        from_attributes=True,
    )


class DashboardResponse(BaseModel):

    total_resumes: int

    completed_analyses: int

    average_score: float

    resumes: list[DashboardResumeItem]