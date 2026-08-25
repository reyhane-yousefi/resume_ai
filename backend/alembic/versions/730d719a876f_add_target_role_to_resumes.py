"""add target role to resumes

Revision ID: 730d719a876f
Revises: ef388eed3c71
Create Date: 2026-07-16 18:11:00.929892
"""

from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = "730d719a876f"
down_revision: Union[str, Sequence[str], None] = "ef388eed3c71"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""

    op.create_index(
        op.f("ix_resume_analyses_status"),
        "resume_analyses",
        ["status"],
        unique=False,
    )

    op.add_column(
        "resumes",
        sa.Column(
            "target_role",
            sa.String(length=100),
            nullable=False,
            server_default="backend_developer",
        ),
    )

    op.alter_column(
        "resumes",
        "target_role",
        server_default=None,
    )

    op.create_index(
        op.f("ix_resumes_target_role"),
        "resumes",
        ["target_role"],
        unique=False,
    )

    op.drop_column(
        "resumes",
        "analysis",
    )


def downgrade() -> None:
    """Downgrade schema."""

    op.add_column(
        "resumes",
        sa.Column(
            "analysis",
            sa.TEXT(),
            nullable=True,
        ),
    )

    op.drop_index(
        op.f("ix_resumes_target_role"),
        table_name="resumes",
    )

    op.drop_column(
        "resumes",
        "target_role",
    )

    op.drop_index(
        op.f("ix_resume_analyses_status"),
        table_name="resume_analyses",
    )