"""add job roles

Revision ID: 6f7665522723
Revises: 1ba6c97d1f31
Create Date: 2026-07-17 20:53:41.684937

"""

from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = "6f7665522723"
down_revision: Union[str, Sequence[str], None] = "1ba6c97d1f31"
branch_labels = None
depends_on = None


def upgrade() -> None:

    op.create_table(
        "job_categories",
        sa.Column(
            "id",
            sa.Integer(),
            nullable=False,
        ),
        sa.Column(
            "name",
            sa.String(length=100),
            nullable=False,
        ),
        sa.Column(
            "description",
            sa.String(length=500),
            nullable=True,
        ),
        sa.Column(
            "created_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("now()"),
            nullable=False,
        ),
        sa.Column(
            "updated_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("now()"),
            nullable=False,
        ),
        sa.PrimaryKeyConstraint("id"),
    )


    op.create_index(
        "ix_job_categories_id",
        "job_categories",
        ["id"],
    )

    op.create_index(
        "ix_job_categories_name",
        "job_categories",
        ["name"],
        unique=True,
    )


    op.create_table(
        "job_roles",
        sa.Column(
            "id",
            sa.Integer(),
            nullable=False,
        ),
        sa.Column(
            "category_id",
            sa.Integer(),
            nullable=False,
        ),
        sa.Column(
            "name",
            sa.String(length=100),
            nullable=False,
        ),
        sa.Column(
            "description",
            sa.Text(),
            nullable=True,
        ),
        sa.Column(
            "created_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("now()"),
            nullable=False,
        ),
        sa.Column(
            "updated_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("now()"),
            nullable=False,
        ),
        sa.ForeignKeyConstraint(
            ["category_id"],
            ["job_categories.id"],
        ),
        sa.PrimaryKeyConstraint("id"),
    )


    op.create_index(
        "ix_job_roles_id",
        "job_roles",
        ["id"],
    )

    op.create_index(
        "ix_job_roles_name",
        "job_roles",
        ["name"],
        unique=True,
    )

    op.create_index(
        "ix_job_roles_category_id",
        "job_roles",
        ["category_id"],
    )


    op.create_table(
        "role_skills",
        sa.Column(
            "id",
            sa.Integer(),
            nullable=False,
        ),
        sa.Column(
            "role_id",
            sa.Integer(),
            nullable=False,
        ),
        sa.Column(
            "skill_id",
            sa.Integer(),
            nullable=False,
        ),
        sa.Column(
            "importance",
            sa.Float(),
            nullable=False,
        ),
        sa.Column(
            "created_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("now()"),
            nullable=False,
        ),
        sa.Column(
            "updated_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("now()"),
            nullable=False,
        ),
        sa.ForeignKeyConstraint(
            ["role_id"],
            ["job_roles.id"],
        ),
        sa.ForeignKeyConstraint(
            ["skill_id"],
            ["skills.id"],
        ),
        sa.PrimaryKeyConstraint("id"),
    )


    op.create_index(
        "ix_role_skills_id",
        "role_skills",
        ["id"],
    )

    op.create_index(
        "ix_role_skills_role_id",
        "role_skills",
        ["role_id"],
    )

    op.create_index(
        "ix_role_skills_skill_id",
        "role_skills",
        ["skill_id"],
    )


def downgrade() -> None:
    op.drop_index(
        "ix_role_skills_skill_id",
        table_name="role_skills",
    )

    op.drop_index(
        "ix_role_skills_role_id",
        table_name="role_skills",
    )

    op.drop_index(
        "ix_role_skills_id",
        table_name="role_skills",
    )

    op.drop_table(
        "role_skills",
    )


    op.drop_index(
        "ix_job_roles_category_id",
        table_name="job_roles",
    )

    op.drop_index(
        "ix_job_roles_name",
        table_name="job_roles",
    )

    op.drop_index(
        "ix_job_roles_id",
        table_name="job_roles",
    )

    op.drop_table(
        "job_roles",
    )


    op.drop_index(
        "ix_job_categories_name",
        table_name="job_categories",
    )

    op.drop_index(
        "ix_job_categories_id",
        table_name="job_categories",
    )

    op.drop_table(
        "job_categories",
    )