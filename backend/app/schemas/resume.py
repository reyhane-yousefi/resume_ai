from pydantic import BaseModel


class ResumeCreate(BaseModel):
    title: str
    summary: str | None = None


class ResumeUpdate(BaseModel):
    title: str | None = None
    summary: str | None = None


class ResumeResponse(BaseModel):
    id: int
    user_id: int
    title: str
    summary: str | None = None

    model_config = {
        "from_attributes": True
    }