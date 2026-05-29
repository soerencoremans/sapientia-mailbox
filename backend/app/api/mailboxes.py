import uuid
import logging

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.repositories.mailbox import create_mailbox, delete_mailbox, get_all_mailboxes
from app.schemas.mailbox import MailboxCreate, MailboxResponse

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/mailboxes")


@router.get("", response_model=list[MailboxResponse])
def list_mailboxes(db: Session = Depends(get_db)):
    return get_all_mailboxes(db)


@router.post("", response_model=MailboxResponse, status_code=201)
def create(payload: MailboxCreate, db: Session = Depends(get_db)):
    try:
        return create_mailbox(db, address=payload.address, display_name=payload.display_name)
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=409, detail="A mailbox with that address already exists")


@router.delete("/{mailbox_id}", status_code=204)
def delete(mailbox_id: uuid.UUID, db: Session = Depends(get_db)):
    if not delete_mailbox(db, mailbox_id):
        raise HTTPException(status_code=404, detail="Mailbox not found")
