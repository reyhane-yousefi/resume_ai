from typing import TYPE_CHECKING

from sqlalchemy import ForeignKey, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base
from app.models.base_model import BaseModel


if TYPE_CHECKING:
    from app.models.job_category import JobCategory
    from app.models.role_skill import RoleSkill
    from app.models.resume import Resume


class JobRole(Base, BaseModel):
    __tablename__ = "job_roles"

    id: Mapped[int] = mapped_column(
        primary_key=True,
        index=True,
    )

    slug: Mapped[str] = mapped_column(
        String(100),
        unique=True,
        nullable=False,
        index=True,
    )

    category_id: Mapped[int] = mapped_column(
        ForeignKey("job_categories.id"),
        nullable=False,
    )

    name: Mapped[str] = mapped_column(
        String(100),
        nullable=False,
    )

    description: Mapped[str | None] = mapped_column(
        Text,
        nullable=True,
    )

    category: Mapped["JobCategory"] = relationship(
        "JobCategory",
        back_populates="roles",
    )

    skills: Mapped[list["RoleSkill"]] = relationship(
        "RoleSkill",
        back_populates="role",
        cascade="all, delete-orphan",
    )

    resumes: Mapped[list["Resume"]] = relationship(
        "Resume",
        back_populates="job_role",
    )