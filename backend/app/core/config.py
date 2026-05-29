import os
from pathlib import Path

from dotenv import load_dotenv
from sqlalchemy.engine import URL

load_dotenv(Path(__file__).resolve().parent.parent.parent / ".env", override=True)

DB_USER = os.getenv("POSTGRES_USER")
DB_PASSWORD = os.getenv("POSTGRES_PASSWORD")
DB_NAME = os.getenv("POSTGRES_DB")
DB_HOST = os.getenv("DB_HOST")
DB_PORT = int(os.getenv("DB_PORT", "5432"))
DB_SSL_QUERY = os.getenv("DB_SSL_QUERY", "")
APP_ENV = os.getenv("APP_ENV", "development")

_ssl: dict[str, str] = {}
if DB_SSL_QUERY:
    for _part in DB_SSL_QUERY.split("&"):
        if "=" in _part:
            _k, _v = _part.split("=", 1)
            _ssl[_k] = _v

DATABASE_URL = URL.create(
    "postgresql+psycopg2",
    username=DB_USER,
    password=DB_PASSWORD,
    host=DB_HOST,
    port=DB_PORT,
    database=DB_NAME,
    query=_ssl,
)
