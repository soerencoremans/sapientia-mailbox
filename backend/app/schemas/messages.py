import uuid
from datetime import datetime

from pydantic import BaseModel


class MessagePreview(BaseModel):
    id: uuid.UUID
    thread_id: uuid.UUID | None
    sender: str
    recipient: str | None
    subject: str
    preview: str | None
    sent_at: datetime | None
    received_at: datetime

    model_config = {"from_attributes": True}


class MessagesResponse(BaseModel):
    messages: list[MessagePreview]
    next_cursor: uuid.UUID | None


class MessageDetail(BaseModel):
    id: uuid.UUID
    thread_id: uuid.UUID | None
    sender: str
    recipient: str | None
    subject: str
    text_body: str | None
    html_body: str | None
    sent_at: datetime | None
    received_at: datetime

    model_config = {"from_attributes": True}
