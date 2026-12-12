"""enforce non nullable activity foreign keys

Revision ID: 160c3f594bc2
Revises: 64f7f4b35827
Create Date: 2026-12-12 18:28:56.805381

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '160c3f594bc2'
down_revision: Union[str, Sequence[str], None] = '64f7f4b35827'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade():
    with op.batch_alter_table("activity_intervals") as batch_op:

        batch_op.alter_column(
            "profile_id",
            existing_type=sa.Integer(),
            nullable=False
        )

        batch_op.alter_column(
            "page_id",
            existing_type=sa.Integer(),
            nullable=False
        )


def downgrade():
    with op.batch_alter_table("activity_intervals") as batch_op:

        batch_op.alter_column(
            "profile_id",
            existing_type=sa.Integer(),
            nullable=True
        )

        batch_op.alter_column(
            "page_id",
            existing_type=sa.Integer(),
            nullable=True
        )
