# CLAUDE.md — Sapientia Mail

Persistent guidance for Claude sessions working on this project.

---

## Project Purpose

Sapientia Mail is a **mailbox UI application**, not an email infrastructure project.

It allows a small organization to manage email addresses (e.g. support@sapientia-app.de) through a custom web interface. External providers handle mail delivery and receipt.

**We are building:** inbox, message view, threading, reply, search, composition.

**We are not building:** SMTP server, IMAP server, spam filter, mail transfer agent, or anything resembling email infrastructure.

---

## Architecture Overview

```
[External Mail Provider]
        |
        | Inbound webhook (HTTP POST)
        v
[Backend: FastAPI]  <-->  [PostgreSQL on Neon]
        |
        | REST API (JSON)
        v
[Frontend: React/TypeScript/Vite]
        |
        | Outbound send via provider API
        v
[External Mail Provider]
```

- **Inbound mail** arrives as webhook payloads from providers like Resend, Mailgun, or Postmark. The backend parses and stores them.
- **Outbound mail** is sent by calling an external provider API (Resend, AWS SES, etc.).
- The backend is the single source of truth. The frontend is a thin UI over the REST API.

## Deployment

- **Backend** is containerised. Run it with `docker compose up` from `backend/`.
- **Frontend** is deployed as a static build (`vite build`) — no Docker, no container.
- **Database** is hosted on Neon (serverless PostgreSQL). The backend connects via `DATABASE_URL`.

---

## Folder Responsibilities

### `backend/`
FastAPI application. Entry point is `app/main.py`.

| Folder | Purpose |
|---|---|
| `app/api/` | FastAPI route handlers (HTTP endpoints) |
| `app/models/` | SQLAlchemy ORM models (database schema) |
| `app/schemas/` | Pydantic v2 request/response schemas |
| `app/services/` | Business logic (threading, sending, parsing) |
| `app/repositories/` | Database query logic (keep SQL out of services) |
| `app/db/` | Database session setup, engine, migrations support |
| `app/core/` | Configuration, settings, shared utilities |
| `tests/` | Backend tests |
| `alembic/` | Database migration scripts |

### `frontend/`
React + TypeScript + Vite application.

| Folder | Purpose |
|---|---|
| `src/api/` | API client functions (typed fetch wrappers) |
| `src/pages/` | Top-level page components (Inbox, Thread, Compose) |
| `src/components/` | Reusable UI components |
| `src/hooks/` | Custom React hooks |
| `src/types/` | TypeScript type definitions |
| `src/utils/` | Pure utility functions |

### `docs/`
| File | Purpose |
|---|---|
| `architecture.md` | System design details and data flow |
| `decisions.md` | Architecture Decision Records (ADRs) |
| `roadmap.md` | Post-MVP considerations |

---

## Development Rules

1. **Keep the MVP simple.** Build only what is needed now.
2. **Avoid premature abstraction.** Duplicate code is better than wrong abstraction.
3. **Avoid feature creep.** If it is not in the MVP scope, do not implement it.
4. **Do not implement mail server functionality.** No SMTP, IMAP, or MTA code.
5. **Treat email as application data.** Emails are rows in a database, not protocol state.
6. **Prefer readability over cleverness.** Code will be read more than written.
7. **Favor explicit code over magic.** Avoid heavy metaclass, decorator, or dynamic dispatch patterns unless clearly justified.
8. **Sanitize all HTML email content before rendering.** Email is hostile external input.
9. **Validate inbound webhook signatures.** Never trust unauthenticated inbound payloads.
10. **Keep frontend and backend responsibilities separated.** Business logic lives in the backend.

---

## MVP Scope

### In Scope
- Mailbox management for a fixed set of addresses
- Inbound webhook ingestion (parse and store)
- Outbound email sending via provider API
- Thread grouping by message references
- Inbox list view (sender, subject, preview, unread, timestamp)
- Thread/conversation view
- Reply composition

### Explicitly Out of Scope for MVP
- IMAP or SMTP server
- Spam filtering
- Draft sync
- Attachments
- Mobile apps
- Push notifications
- AI features
- Multiple organizations or complex permissions
- Ticketing or workflow automation
- Email marketing

---

## Long-Term Direction

These are possible future enhancements. They should **not** influence MVP decisions.

- Attachment support
- Advanced search (full-text, filters)
- Tagging and labels
- Internal notes (private annotations on threads)
- Multi-user support with per-mailbox permissions
- Audit logging

---

## Running Database Queries

The database is hosted on Neon. The connection string is available in the environment as `$NEONDB_MAIL_URL`.

**Run a one-off query:**
```bash
psql "$NEONDB_MAIL_URL" -c "SELECT * FROM messages LIMIT 10;"
```

**Open an interactive session:**
```bash
psql "$NEONDB_MAIL_URL"
```

**List tables:**
```bash
psql "$NEONDB_MAIL_URL" -c "\dt"
```

**Describe a table:**
```bash
psql "$NEONDB_MAIL_URL" -c "\d table_name"
```

`psql` (PostgreSQL 16) is available on this machine. The variable must be set in the shell before Claude can use it — if it is not present, ask the user to run `export NEONDB_MAIL_URL=...` or source their `.env`.

---

## Security Notes

- Store raw email content as received.
- Always sanitize HTML before rendering in the UI.
- Strip all `<script>` tags and inline event handlers.
- Validate inbound webhook HMAC signatures before processing.
- Never trust or execute content from inbound emails.
