from datetime import datetime

from pydantic import BaseModel, ConfigDict


class ResumeResponse(BaseModel):

    id: int

    title: str

    summary: str | None = None

    file_path: str | None = None

    job_role_id: int | None = None

    created_at: datetime

    updated_at: datetime

    model_config = ConfigDict(
        from_attributes=True,
    )


class ResumeListItem(BaseModel):
    """
    Resume item for history list.
    """

    id: int

    title: str

    summary: str | None = None

    job_role_id: int | None = None

    created_at: datetime

    model_config = ConfigDict(
        from_attributes=True,
    )


class ResumeHistoryResponse(BaseModel):
    """
    Response model for resume history.
    """

    items: list[ResumeListItem]

    total: int