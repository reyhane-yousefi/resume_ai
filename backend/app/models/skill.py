from typing import TYPE_CHECKING

from sqlalchemy import (
    Boolean,
    Float,
    ForeignKey,
    String,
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
    from app.models.resume_skill import ResumeSkill
    from app.models.role_skill import RoleSkill


class Skill(Base, BaseModel):
    __tablename__ = "skills"

    id: Mapped[int] = mapped_column(
        primary_key=True,
        index=True,
    )

    slug: Mapped[str] = mapped_column(
        String(150),
        unique=True,
        nullable=False,
        index=True,
    )

    name: Mapped[str] = mapped_column(
        String(100),
        unique=True,
        nullable=False,
        index=True,
    )

    category: Mapped[str] = mapped_column(
        String(100),
        nullable=False,
        index=True,
    )

    subcategory: Mapped[str | None] = mapped_column(
        String(100),
        nullable=True,
    )

    description: Mapped[str | None] = mapped_column(
        Text,
        nullable=True,
    )

    weight: Mapped[float] = mapped_column(
        Float,
        default=1.0,
    )

    is_active: Mapped[bool] = mapped_column(
        Boolean,
        default=True,
    )

    aliases: Mapped[list["SkillAlias"]] = relationship(
        "SkillAlias",
        back_populates="skill",
        cascade="all, delete-orphan",
    )

    resume_skills: Mapped[list["ResumeSkill"]] = relationship(
        "ResumeSkill",
        back_populates="skill",
        cascade="all, delete-orphan",
    )

    role_skills: Mapped[list["RoleSkill"]] = relationship(
        "RoleSkill",
        back_populates="skill",
        cascade="all, delete-orphan",
    )

    
class SkillAlias(Base, BaseModel):

    __tablename__ = "skill_aliases"

    id: Mapped[int] = mapped_column(
        primary_key=True,
        index=True,
    )

    alias: Mapped[str] = mapped_column(
        String(150),
        unique=True,
        nullable=False,
        index=True,
    )

    skill_id: Mapped[int] = mapped_column(
        ForeignKey("skills.id"),
        nullable=False,
        index=True,
    )

    skill: Mapped["Skill"] = relationship(
        "Skill",
        back_populates="aliases",
    )