"""add article categories and tags relationships

Revision ID: 643e047578b8
Revises: c6a544f6c36f
Create Date: 2026-12-27 18:22:29.299829

"""

from typing import Sequence, Union

import sqlalchemy as sa
from alembic import op

# revision identifiers, used by Alembic.
revision: str = "643e047578b8"
down_revision: Union[str, Sequence[str], None] = "c6a544f6c36f"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""

    op.create_table(
        "article_tags",
        sa.Column("article_id", sa.Integer(), nullable=False),
        sa.Column("tag_id", sa.Integer(), nullable=False),
        sa.ForeignKeyConstraint(
            ["article_id"],
            ["articles.id"],
            ondelete="CASCADE",
        ),
        sa.ForeignKeyConstraint(
            ["tag_id"],
            ["tags.id"],
            ondelete="CASCADE",
        ),
        sa.PrimaryKeyConstraint("article_id", "tag_id"),
    )

    with op.batch_alter_table("articles") as batch_op:
        batch_op.add_column(
            sa.Column("category_id", sa.Integer(), nullable=True)
        )
        batch_op.create_foreign_key(
            "fk_articles_category_id_categories",
            "categories",
            ["category_id"],
            ["id"],
            ondelete="SET NULL",
        )
        batch_op.create_index(
            "ix_articles_category_id",
            ["category_id"],
            unique=False,
        )


def downgrade() -> None:
    """Downgrade schema."""

    with op.batch_alter_table("articles") as batch_op:
        batch_op.drop_constraint(
            "fk_articles_category_id_categories",
            type_="foreignkey",
        )
        batch_op.drop_index("ix_articles_category_id")
        batch_op.drop_column("category_id")

    op.drop_table("article_tags")
