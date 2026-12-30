
"""add article deleted at

Revision ID: 20fdd4c3a30c
Revises: 643e047578b8
Create Date: 2026-12-30 09:56:46.890209

"""

from typing import Sequence, Union

import sqlalchemy as sa
from alembic import op

# revision identifiers, used by Alembic.
revision: str = "20fdd4c3a30c"
down_revision: Union[str, Sequence[str], None] = "643e047578b8"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""

    with op.batch_alter_table("articles") as batch_op:
        batch_op.add_column(
            sa.Column(
                "deleted_at",
                sa.DateTime(timezone=True),
                nullable=True,
            )
        )


def downgrade() -> None:
    """Downgrade schema."""

    with op.batch_alter_table("articles") as batch_op:
        batch_op.drop_column("deleted_at")
