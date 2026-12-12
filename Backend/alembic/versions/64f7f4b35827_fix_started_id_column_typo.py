"""fix started_id column typo

Revision ID: 64f7f4b35827
Revises: c17d6bf03af3
Create Date: 2026-12-12 18:22:55.282986

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '64f7f4b35827'
down_revision: Union[str, Sequence[str], None] = 'c17d6bf03af3'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade():
    with op.batch_alter_table("activity_intervals") as batch_op:
        batch_op.alter_column(
            "started_id",
            new_column_name="started_at"
        )


def downgrade():
    with op.batch_alter_table("activity_intervals") as batch_op:
        batch_op.alter_column(
            "started_at",
            new_column_name="started_id"
        )