"""add_recipient_to_messages

Revision ID: c1a2b3d4e5f6
Revises: af3e20436006
Create Date: 2026-05-29 12:00:00.000000+00:00

"""
from typing import Sequence, Union

import sqlalchemy as sa
from alembic import op

revision: str = "c1a2b3d4e5f6"
down_revision: Union[str, None] = "af3e20436006"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.add_column("messages", sa.Column("recipient", sa.String(length=1000), nullable=True))


def downgrade() -> None:
    op.drop_column("messages", "recipient")
