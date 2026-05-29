import uuid
import logging

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.repositories.message import get_message_by_id, list_messages
from app.schemas.messages import MessageDetail, MessagePreview, MessagesResponse

logger = logging.getLogger(__name__)

router = APIRouter()

_PREVIEW_LENGTH = 150


def _preview(text_body: str | None) -> str | None:
    if not text_body:
        return None
    text = text_body.strip()
    return text[:_PREVIEW_LENGTH] + ("…" if len(text) > _PREVIEW_LENGTH else "")


@router.get("/messages", response_model=MessagesResponse)
def get_messages(
    sender: str | None = Query(None),
    recipient: str | None = Query(None),
    before_id: uuid.UUID | None = Query(None),
    limit: int = Query(default=50, ge=1, le=100),
    db: Session = Depends(get_db),
):
    if not sender and not recipient:
        raise HTTPException(status_code=422, detail="At least one of 'sender' or 'recipient' must be specified")

    rows = list_messages(db, sender=sender, recipient=recipient, before_id=before_id, limit=limit + 1)

    has_more = len(rows) > limit
    if has_more:
        rows = rows[:limit]

    previews = [
        MessagePreview(
            id=msg.id,
            thread_id=msg.thread_id,
            sender=msg.sender,
            recipient=msg.recipient,
            subject=msg.subject,
            preview=_preview(msg.text_body),
            sent_at=msg.sent_at,
            received_at=msg.received_at,
        )
        for msg in rows
    ]

    return MessagesResponse(
        messages=previews,
        next_cursor=rows[-1].id if has_more else None,
    )


@router.get("/messages/{message_id}", response_model=MessageDetail)
def get_message(message_id: uuid.UUID, db: Session = Depends(get_db)):
    message = get_message_by_id(db, message_id)
    if not message:
        raise HTTPException(status_code=404, detail="Message not found")
    return message
