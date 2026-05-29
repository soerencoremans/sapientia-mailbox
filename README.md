# Sapientia Mail

A lightweight self-hosted mailbox application for managing organizational email addresses through a custom web interface.

## What This Is

Sapientia Mail is a mailbox UI — not a mail server. It provides:

- Inbox and message views for managed email addresses
- Email threading and conversation history
- Email composition and reply
- Email search and management

External providers handle all mail transport (inbound routing via webhooks, outbound delivery via API).

## What This Is Not

- Not an SMTP or IMAP server
- Not a mail transfer agent
- Not a Gmail replacement
- Not a general-purpose email provider

## Stack

| Layer    | Technology                          |
|----------|-------------------------------------|
| Backend  | Python, FastAPI, SQLAlchemy 2, Pydantic v2 |
| Frontend | React, TypeScript, Vite             |
| Database | PostgreSQL (hosted on Neon)         |
| Deploy   | Backend via Docker, frontend via Vite build |

## Project Structure

```
sapientia-mail/
├── backend/                  # FastAPI application + Docker
│   └── docker-compose.yml    # Backend + DB services
├── frontend/                 # React/TypeScript UI (built with Vite)
└── docs/                     # Architecture and decisions
```

## Deployment

- **Backend** is containerised and run via `backend/docker-compose.yml`.
- **Frontend** is built with `vite build` and served statically — no Docker needed.
- **Database** is hosted externally on [Neon](https://neon.tech).

## Getting Started

### Backend

```bash
cd backend
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env   # fill in NEONDB_MAIL_URL or individual Postgres vars
alembic upgrade head   # run migrations
uvicorn app.main:app --reload
```

See `backend/README.md` for full setup details.

### Frontend

Frontend setup instructions will be added once the React application is scaffolded.

## Managed Addresses (Example)

- support@sapientia-app.de
- admin@sapientia-app.de
- billing@sapientia-app.de
