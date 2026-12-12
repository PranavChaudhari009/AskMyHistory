"""synchronize timestamp server defaults

Revision ID: 487cd6ae100a
Revises: ab31a9b28b25
Create Date: 2026-12-12 18:35:13.614458

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '487cd6ae100a'
down_revision: Union[str, Sequence[str], None] = 'ab31a9b28b25'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None




def upgrade():

    with op.batch_alter_table("index_jobs") as batch_op:

        batch_op.alter_column(
            "created_id",
            existing_type=sa.DateTime(),
            existing_nullable=False,
            server_default=sa.text("CURRENT_TIMESTAMP")
        )

    with op.batch_alter_table("search_documents") as batch_op:

        batch_op.alter_column(
            "created_at",
            existing_type=sa.DateTime(),
            existing_nullable=False,
            server_default=sa.text("CURRENT_TIMESTAMP")
        )

        batch_op.alter_column(
            "updated_at",
            existing_type=sa.DateTime(),
            existing_nullable=False,
            server_default=sa.text("CURRENT_TIMESTAMP")
        )

    with op.batch_alter_table("visits") as batch_op:

        batch_op.alter_column(
            "created_at",
            existing_type=sa.DateTime(),
            existing_nullable=False,
            server_default=sa.text("CURRENT_TIMESTAMP")
        )

    with op.batch_alter_table("wellbeing_goals") as batch_op:

        batch_op.alter_column(
            "created_at",
            existing_type=sa.DateTime(),
            existing_nullable=False,
            server_default=sa.text("CURRENT_TIMESTAMP")
        )

        batch_op.alter_column(
            "updated_at",
            existing_type=sa.DateTime(),
            existing_nullable=False,
            server_default=sa.text("CURRENT_TIMESTAMP")
        )


def downgrade():

    columns = {
        "index_jobs": ["created_id"],
        "search_documents": ["created_at", "updated_at"],
        "visits": ["created_at"],
        "wellbeing_goals": ["created_at", "updated_at"]
    }

    for table, column_names in columns.items():

        with op.batch_alter_table(table) as batch_op:

            for column in column_names:

                batch_op.alter_column(
                    column,
                    existing_type=sa.DateTime(),
                    existing_nullable=False,
                    server_default=None
                )
