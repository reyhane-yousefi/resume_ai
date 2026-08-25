from typing import TYPE_CHECKING

from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base
from app.models.base_model import BaseModel


if TYPE_CHECKING:
    from app.models.job_role import JobRole


class JobCategory(Base, BaseModel):
    __tablename__ = "job_categories"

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

    name: Mapped[str] = mapped_column(
        String(100),
        unique=True,
        nullable=False,
    )

    description: Mapped[str | None] = mapped_column(
        String(500),
        nullable=True,
    )

    roles: Mapped[list["JobRole"]] = relationship(
        "JobRole",
        back_populates="category",
        cascade="all, delete-orphan",
    )