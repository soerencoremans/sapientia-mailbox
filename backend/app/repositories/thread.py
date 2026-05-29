import re
import uuid
from datetime import datetime

from sqlalchemy.orm import Session

from app.models.thread import Thread

_SUBJECT_PREFIX_RE = re.compile(r"^(re|fwd?|aw|sv):\s*", re.IGNORECASE)


def _normalize_subject(subject: str) -> str:
    return _SUBJECT_PREFIX_RE.sub("", subject).strip()


def get_or_create_thread(db: Session, *, mailbox_id: uuid.UUID, subject: str, now: datetime) -> Thread:
    normalized = _normalize_subject(subject)
    thread = (
        db.query(Thread)
        .filter(Thread.mailbox_id == mailbox_id)
        .filter(Thread.subject == normalized)
        .first()
    )
    if thread:
        thread.last_message_at = now
        return thread

    thread = Thread(mailbox_id=mailbox_id, subject=normalized, last_message_at=now)
    db.add(thread)
    db.flush()
    return thread
