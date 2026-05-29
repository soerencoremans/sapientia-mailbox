import logging
import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText

from app.core.config import MAIL_PASS, MAIL_PORT, MAIL_SERVER, MAIL_SSL_TLS, MAIL_STARTTLS, MAIL_USER

logger = logging.getLogger(__name__)


def send_email(
    from_address: str,
    to_address: str,
    subject: str,
    html_body: str | None = None,
    text_body: str | None = None,
) -> None:
    msg = MIMEMultipart("alternative")
    msg["From"] = from_address
    msg["To"] = to_address
    msg["Subject"] = subject

    if text_body:
        msg.attach(MIMEText(text_body, "plain", "utf-8"))
    if html_body:
        msg.attach(MIMEText(html_body, "html", "utf-8"))

    smtp_class = smtplib.SMTP_SSL if MAIL_SSL_TLS else smtplib.SMTP
    with smtp_class(MAIL_SERVER, MAIL_PORT) as smtp:
        if MAIL_STARTTLS:
            smtp.starttls()
        if MAIL_USER and MAIL_PASS:
            smtp.login(MAIL_USER, MAIL_PASS)
        smtp.sendmail(from_address, [to_address], msg.as_bytes())
