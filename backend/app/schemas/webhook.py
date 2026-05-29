from typing import Any

from pydantic import BaseModel


class ResendWebhookPayload(BaseModel):
    type: str
    created_at: str | None = None
    data: dict[str, Any] | None = None
