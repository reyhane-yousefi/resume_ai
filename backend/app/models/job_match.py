from typing import TYPE_CHECKING

from sqlalchemy import Float, ForeignKey, JSON
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base
from app.models.base_model import BaseModel


if TYPE_CHECKING:
    from app.models.resume import Resume
    from app.models.job import Job


class JobMatch(Base, BaseModel):
    __tablename__ = "job_matches"

    id: Mapped[int] = mapped_column(
        primary_key=True,
        index=True,
    )

    resume_id: Mapped[int] = mapped_column(
        ForeignKey(
            "resumes.id",
            ondelete="CASCADE",
        ),
        nullable=False,
        index=True,
    )

    job_id: Mapped[int] = mapped_column(
        ForeignKey(
            "jobs.id",
            ondelete="CASCADE",
        ),
        nullable=False,
        index=True,
    )

    overall_score: Mapped[float | None] = mapped_column(
        Float,
        nullable=True,
    )

    skill_score: Mapped[float | None] = mapped_column(
        Float,
        nullable=True,
    )

    keyword_score: Mapped[float | None] = mapped_column(
        Float,
        nullable=True,
    )

    semantic_score: Mapped[float | None] = mapped_column(
        Float,
        nullable=True,
    )

    result_json: Mapped[dict | None] = mapped_column(
        JSON,
        nullable=True,
    )

    resume: Mapped["Resume"] = relationship(
        "Resume",
        back_populates="job_matches",
    )

    job: Mapped["Job"] = relationship(
        "Job",
        back_populates="matches",
    )