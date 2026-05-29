import logging
from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.api.mailboxes import router as mailboxes_router
from app.api.messages import router as messages_router
from app.api.send import router as send_router
from app.api.webhooks import router as webhooks_router
from app.core.config import APP_ENV
from app.db.session import check_connection

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(name)s — %(message)s",
)
logger = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI):
    logger.info("Starting Sapientia Mail [env=%s]", APP_ENV)
    check_connection()
    yield
    logger.info("Sapientia Mail shutting down")


app = FastAPI(title="Sapientia Mail", lifespan=lifespan)

app.include_router(webhooks_router, prefix="/webhooks")
app.include_router(mailboxes_router)
app.include_router(send_router)
app.include_router(messages_router)
