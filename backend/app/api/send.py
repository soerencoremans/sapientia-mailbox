import logging
from datetime import datetime, timezone

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.repositories.mailbox import get_mailbox_by_address
from app.repositories.message import create_message
from app.repositories.thread import get_or_create_thread
from app.schemas.send import SendEmailRequest, SendEmailResponse
from app.services.mail import send_email

logger = logging.getLogger(__name__)

router = APIRouter()


@router.post("/send", response_model=SendEmailResponse)
def send(payload: SendEmailRequest, db: Session = Depends(get_db)):
    mailbox = get_mailbox_by_address(db, payload.from_address)
    if not mailbox:
        raise HTTPException(status_code=400, detail="Sending address is not a registered mailbox")

    try:
        send_email(
            from_address=payload.from_address,
            to_address=payload.to,
            subject=payload.subject,
            html_body=payload.html_body,
            text_body=payload.text_body,
        )
    except Exception as e:
        logger.error("Failed to send email from %s to %s: %s", payload.from_address, payload.to, e)
        raise HTTPException(status_code=502, detail="Failed to send email")

    now = datetime.now(timezone.utc)
    thread = get_or_create_thread(db, mailbox_id=mailbox.id, subject=payload.subject, now=now)
    create_message(
        db,
        thread_id=thread.id,
        sender=payload.from_address,
        recipient=payload.to,
        subject=payload.subject,
        text_body=payload.text_body,
        html_body=payload.html_body,
        sent_at=now,
        received_at=now,
    )
    db.commit()

    return SendEmailResponse(status="sent")
