import uuid

from sqlalchemy.orm import Session

from app.models.mailbox import Mailbox


def get_mailbox_by_address(db: Session, address: str) -> Mailbox | None:
    return db.query(Mailbox).filter(Mailbox.address == address).first()


def get_all_mailboxes(db: Session) -> list[Mailbox]:
    return db.query(Mailbox).order_by(Mailbox.address).all()


def create_mailbox(db: Session, *, address: str, display_name: str | None) -> Mailbox:
    mailbox = Mailbox(address=address, display_name=display_name)
    db.add(mailbox)
    db.commit()
    db.refresh(mailbox)
    return mailbox


def delete_mailbox(db: Session, mailbox_id: uuid.UUID) -> bool:
    mailbox = db.query(Mailbox).filter(Mailbox.id == mailbox_id).first()
    if not mailbox:
        return False
    db.delete(mailbox)
    db.commit()
    return True
