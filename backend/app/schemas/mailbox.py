import uuid
from datetime import datetime

from pydantic import BaseModel


class MailboxCreate(BaseModel):
    address: str
    display_name: str | None = None


class MailboxResponse(BaseModel):
    id: uuid.UUID
    address: str
    display_name: str | None
    created_at: datetime

    model_config = {"from_attributes": True}
