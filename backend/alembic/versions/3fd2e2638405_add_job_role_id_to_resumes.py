"""add job_role_id to resumes

Revision ID: 3fd2e2638405
Revises: 6f7665522723
Create Date: 2026-07-20 18:23:39.963734

"""

from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


revision: str = "3fd2e2638405"

down_revision: Union[str, Sequence[str], None] = "6f7665522723"

branch_labels = None

depends_on = None



def upgrade() -> None:

    # resume analyses changes

    op.alter_column(
        "resume_analyses",
        "status",
        existing_type=sa.VARCHAR(length=30),
        type_=sa.String(length=50),
        existing_nullable=False,
    )


    op.alter_column(
        "resume_analyses",
        "error_message",
        existing_type=sa.VARCHAR(length=1000),
        type_=sa.Text(),
        existing_nullable=True,
    )


    op.drop_index(
        op.f("ix_resume_analyses_status"),
        table_name="resume_analyses",
    )



    # resume contents changes

    op.add_column(
        "resume_contents",
        sa.Column(
            "text",
            sa.Text(),
            nullable=True,
        ),
    )


    op.execute(
        """
        UPDATE resume_contents
        SET text = ''
        WHERE text IS NULL
        """
    )


    op.alter_column(
        "resume_contents",
        "text",
        nullable=False,
    )


    op.drop_constraint(
        op.f("resume_contents_resume_id_key"),
        "resume_contents",
        type_="unique",
    )


    op.create_index(
        op.f("ix_resume_contents_resume_id"),
        "resume_contents",
        ["resume_id"],
        unique=True,
    )


    op.drop_column(
        "resume_contents",
        "extracted_text",
    )



    # resume skills foreign keys

    op.drop_constraint(
        op.f("resume_skills_resume_id_fkey"),
        "resume_skills",
        type_="foreignkey",
    )


    op.drop_constraint(
        op.f("resume_skills_skill_id_fkey"),
        "resume_skills",
        type_="foreignkey",
    )


    op.create_foreign_key(
        None,
        "resume_skills",
        "skills",
        ["skill_id"],
        ["id"],
        ondelete="CASCADE",
    )


    op.create_foreign_key(
        None,
        "resume_skills",
        "resumes",
        ["resume_id"],
        ["id"],
        ondelete="CASCADE",
    )



    # resumes job role migration

    op.add_column(
        "resumes",
        sa.Column(
            "job_role_id",
            sa.Integer(),
            nullable=True,
        ),
    )


    op.create_index(
        op.f("ix_resumes_job_role_id"),
        "resumes",
        ["job_role_id"],
        unique=False,
    )


    op.create_foreign_key(
        None,
        "resumes",
        "job_roles",
        ["job_role_id"],
        ["id"],
    )


    op.drop_index(
        op.f("ix_resumes_target_role"),
        table_name="resumes",
    )


    op.drop_column(
        "resumes",
        "target_role",
    )





def downgrade() -> None:


    op.add_column(
        "resumes",
        sa.Column(
            "target_role",
            sa.VARCHAR(length=100),
            nullable=False,
        ),
    )


    op.drop_constraint(
        None,
        "resumes",
        type_="foreignkey",
    )


    op.drop_index(
        op.f("ix_resumes_job_role_id"),
        table_name="resumes",
    )


    op.drop_column(
        "resumes",
        "job_role_id",
    )


    op.add_column(
        "resume_contents",
        sa.Column(
            "extracted_text",
            sa.VARCHAR(),
            nullable=False,
        ),
    )


    op.drop_column(
        "resume_contents",
        "text",
    )


    op.alter_column(
        "resume_analyses",
        "error_message",
        existing_type=sa.Text(),
        type_=sa.VARCHAR(length=1000),
        existing_nullable=True,
    )


    op.alter_column(
        "resume_analyses",
        "status",
        existing_type=sa.String(length=50),
        type_=sa.VARCHAR(length=30),
        existing_nullable=False,
    )