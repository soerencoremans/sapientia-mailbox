import uuid
from datetime import datetime

from sqlalchemy import and_, or_
from sqlalchemy.orm import Session

from app.models.message import Message


def create_message(
    db: Session,
    *,
    thread_id: uuid.UUID,
    sender: str,
    recipient: str | None,
    subject: str,
    text_body: str | None,
    html_body: str | None,
    resend_email_id: str | None = None,
    message_id: str | None = None,
    sent_at: datetime | None = None,
    received_at: datetime,
) -> Message:
    message = Message(
        thread_id=thread_id,
        sender=sender,
        recipient=recipient,
        subject=subject,
        text_body=text_body,
        html_body=html_body,
        resend_email_id=resend_email_id,
        message_id=message_id,
        sent_at=sent_at,
        received_at=received_at,
    )
    db.add(message)
    return message


def get_message_by_id(db: Session, message_id: uuid.UUID) -> Message | None:
    return db.query(Message).filter(Message.id == message_id).first()


def list_messages(
    db: Session,
    *,
    sender: str | None = None,
    recipient: str | None = None,
    before_id: uuid.UUID | None = None,
    limit: int = 50,
) -> list[Message]:
    query = db.query(Message)

    if sender:
        query = query.filter(Message.sender == sender)
    if recipient:
        query = query.filter(Message.recipient == recipient)

    if before_id is not None:
        cursor = (
            db.query(Message.received_at, Message.id)
            .filter(Message.id == before_id)
            .first()
        )
        if cursor:
            cursor_received_at, cursor_id = cursor
            query = query.filter(
                or_(
                    Message.received_at < cursor_received_at,
                    and_(
                        Message.received_at == cursor_received_at,
                        Message.id < cursor_id,
                    ),
                )
            )

    return (
        query
        .order_by(Message.received_at.desc(), Message.id.desc())
        .limit(limit)
        .all()
    )
