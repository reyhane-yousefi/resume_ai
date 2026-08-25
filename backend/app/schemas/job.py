from datetime import datetime

from pydantic import BaseModel, ConfigDict


class JobCreateRequest(BaseModel):
    url: str


class JobResponse(BaseModel):
    id: int
    url: str
    title: str | None = None
    company: str | None = None
    description: str
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(
        from_attributes=True,
    )