import logging
from datetime import datetime, timezone

from fastapi import APIRouter, Depends, Request
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.models.raw_email_event import RawEmailEvent

logger = logging.getLogger(__name__)

router = APIRouter()


@router.post("/resend/inbound")
async def resend_inbound(request: Request, db: Session = Depends(get_db)):
    body = await request.json()
    event_type = body.get("type", "unknown")

    logger.info("Received Resend webhook: %s", event_type)

    event = RawEmailEvent(
        event_type=event_type,
        payload_json=body,
        received_at=datetime.now(timezone.utc),
    )
    db.add(event)
    db.commit()

    return {"status": "ok"}
