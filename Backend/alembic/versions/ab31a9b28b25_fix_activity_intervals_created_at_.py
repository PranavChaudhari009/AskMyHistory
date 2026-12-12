"""fix activity intervals created_at server default

Revision ID: ab31a9b28b25
Revises: 160c3f594bc2
Create Date: 2026-12-12 18:32:12.500254

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'ab31a9b28b25'
down_revision: Union[str, Sequence[str], None] = '160c3f594bc2'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade():
    with op.batch_alter_table("activity_intervals") as batch_op:
        batch_op.alter_column(
            "created_at",
            existing_type=sa.DateTime(),
            existing_nullable=False,
            server_default=sa.text("CURRENT_TIMESTAMP")
        )


def downgrade():
    with op.batch_alter_table("activity_intervals") as batch_op:
        batch_op.alter_column(
            "created_at",
            existing_type=sa.DateTime(),
            existing_nullable=False,
            server_default=None
        )