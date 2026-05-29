"""add_messages_indexes

Revision ID: d1e2f3a4b5c6
Revises: c1a2b3d4e5f6
Create Date: 2026-05-29 13:00:00.000000+00:00

"""
from typing import Sequence, Union

from alembic import op

revision: str = "d1e2f3a4b5c6"
down_revision: Union[str, None] = "c1a2b3d4e5f6"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.create_index("ix_messages_sender_received_at", "messages", ["sender", "received_at", "id"])
    op.create_index("ix_messages_recipient_received_at", "messages", ["recipient", "received_at", "id"])


def downgrade() -> None:
    op.drop_index("ix_messages_recipient_received_at", table_name="messages")
    op.drop_index("ix_messages_sender_received_at", table_name="messages")
