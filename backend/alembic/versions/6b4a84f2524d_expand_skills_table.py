"""expand skills table

Revision ID: 6b4a84f2524d
Revises: 20145bea2b5c
Create Date: 2026-07-17 15:40:44.044343

"""

from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = "6b4a84f2524d"
down_revision: Union[str, Sequence[str], None] = "20145bea2b5c"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""

    op.add_column(
        "skills",
        sa.Column(
            "subcategory",
            sa.String(length=100),
            nullable=True,
        ),
    )

    op.add_column(
        "skills",
        sa.Column(
            "description",
            sa.Text(),
            nullable=True,
        ),
    )

    op.add_column(
        "skills",
        sa.Column(
            "is_active",
            sa.Boolean(),
            nullable=False,
            server_default=sa.true(),
        ),
    )

    op.create_index(
        op.f("ix_skills_category"),
        "skills",
        ["category"],
        unique=False,
    )


def downgrade() -> None:
    """Downgrade schema."""

    op.drop_index(
        op.f("ix_skills_category"),
        table_name="skills",
    )

    op.drop_column(
        "skills",
        "is_active",
    )

    op.drop_column(
        "skills",
        "description",
    )

    op.drop_column(
        "skills",
        "subcategory",
    )