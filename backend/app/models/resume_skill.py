from typing import TYPE_CHECKING

from sqlalchemy import (
    Float,
    ForeignKey,
    Text,
)

from sqlalchemy.orm import (
    Mapped,
    mapped_column,
    relationship,
)

from app.db.base import Base
from app.models.base_model import BaseModel


if TYPE_CHECKING:
    from app.models.resume import Resume
    from app.models.skill import Skill


class ResumeSkill(Base, BaseModel):

    __tablename__ = "resume_skills"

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

    skill_id: Mapped[int] = mapped_column(
        ForeignKey(
            "skills.id",
            ondelete="CASCADE",
        ),
        nullable=False,
        index=True,
    )

    confidence: Mapped[float] = mapped_column(
        Float,
        nullable=False,
    )

    evidence: Mapped[str | None] = mapped_column(
        Text,
        nullable=True,
    )

    resume: Mapped["Resume"] = relationship(
        "Resume",
        back_populates="skills",
    )

    skill: Mapped["Skill"] = relationship(
        "Skill",
        back_populates="resume_skills",
    )