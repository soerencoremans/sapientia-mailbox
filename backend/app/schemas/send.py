from pydantic import BaseModel


class SendEmailRequest(BaseModel):
    from_address: str
    to: str
    subject: str
    html_body: str | None = None
    text_body: str | None = None


class SendEmailResponse(BaseModel):
    status: str
