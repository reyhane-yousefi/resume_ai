from typing import TYPE_CHECKING

from sqlalchemy import ForeignKey, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base
from app.models.base_model import BaseModel
from app.models.job_role import JobRole


if TYPE_CHECKING:
    from app.models.user import User
    from app.models.resume_analysis import ResumeAnalysis
    from app.models.resume_content import ResumeContent
    from app.models.resume_skill import ResumeSkill
    from app.models.job_match import JobMatch


class Resume(Base, BaseModel):

    __tablename__ = "resumes"

    id: Mapped[int] = mapped_column(
        primary_key=True,
        index=True,
    )

    user_id: Mapped[int] = mapped_column(
        ForeignKey(
            "users.id",
            ondelete="CASCADE",
        ),
        nullable=False,
        index=True,
    )

    title: Mapped[str] = mapped_column(
        String(255),
        nullable=False,
    )

    summary: Mapped[str | None] = mapped_column(
        Text,
        nullable=True,
    )

    file_path: Mapped[str | None] = mapped_column(
        String(500),
        nullable=True,
    )

    job_role_id: Mapped[int | None] = mapped_column(
        ForeignKey("job_roles.id"),
        nullable=True,
        index=True,
    )

    job_role: Mapped["JobRole"] = relationship(
        "JobRole",
        back_populates="resumes",
    )

    user: Mapped["User"] = relationship(
        "User",
        back_populates="resumes",
    )

    analyses: Mapped[list["ResumeAnalysis"]] = relationship(
        "ResumeAnalysis",
        back_populates="resume",
        cascade="all, delete-orphan",
    )

    content: Mapped["ResumeContent"] = relationship(
        "ResumeContent",
        back_populates="resume",
        uselist=False,
        cascade="all, delete-orphan",
    )

    skills: Mapped[list["ResumeSkill"]] = relationship(
        "ResumeSkill",
        back_populates="resume",
        cascade="all, delete-orphan",
    )

    job_matches: Mapped[list["JobMatch"]] = relationship(
        "JobMatch",
        back_populates="resume",
        cascade="all, delete-orphan",
    )