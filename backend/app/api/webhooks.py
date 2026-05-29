import logging
from datetime import datetime, timezone
from email.utils import parsedate_to_datetime

from fastapi import APIRouter, Depends, Request
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.models.raw_email_event import RawEmailEvent
from app.repositories.mailbox import get_mailbox_by_address
from app.repositories.message import create_message
from app.repositories.thread import get_or_create_thread

logger = logging.getLogger(__name__)

router = APIRouter()


def _header_value(headers: list[dict], name: str) -> str | None:
    for h in headers:
        if h.get("name", "").lower() == name.lower():
            return h.get("value")
    return None


def _parse_sent_at(headers: list[dict]) -> datetime | None:
    date_str = _header_value(headers, "Date")
    if not date_str:
        return None
    try:
        return parsedate_to_datetime(date_str)
    except Exception:
        return None


@router.post("/resend/inbound")
async def resend_inbound(request: Request, db: Session = Depends(get_db)):
    body = await request.json()
    event_type = body.get("type", "unknown")
    now = datetime.now(timezone.utc)

    logger.info("Received Resend webhook: %s", event_type)

    event = RawEmailEvent(
        event_type=event_type,
        payload_json=body,
        received_at=now,
    )
    db.add(event)

    if event_type == "email.received":
        _process_inbound(db, body.get("data", {}), now)
        event.processed_at = now

    db.commit()
    return {"status": "ok"}


def _process_inbound(db: Session, data: dict, now: datetime) -> None:
    to_list: list[str] = data.get("to", [])
    sender: str = data.get("from", "")
    subject: str = data.get("subject", "(no subject)")
    headers: list[dict] = data.get("headers", [])
    resend_email_id: str | None = data.get("email_id")
    message_id: str | None = _header_value(headers, "Message-ID")
    sent_at = _parse_sent_at(headers)
    recipient = ", ".join(to_list) if to_list else None

    for address in to_list:
        mailbox = get_mailbox_by_address(db, address)
        if not mailbox:
            logger.info("No mailbox for address %s, skipping", address)
            continue

        thread = get_or_create_thread(db, mailbox_id=mailbox.id, subject=subject, now=now)
        create_message(
            db,
            thread_id=thread.id,
            sender=sender,
            recipient=recipient,
            subject=subject,
            text_body=data.get("text"),
            html_body=data.get("html"),
            resend_email_id=resend_email_id,
            message_id=message_id,
            sent_at=sent_at,
            received_at=now,
        )
        logger.info("Stored inbound message for mailbox %s", address)
