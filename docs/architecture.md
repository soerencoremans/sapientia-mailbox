# Architecture

## Overview

Sapientia Mail is a three-tier application:

1. **Frontend** — React SPA served statically or via Vite dev server
2. **Backend** — FastAPI REST API
3. **Database** — PostgreSQL

External mail providers handle all transport-layer concerns.

## Data Flow

### Inbound Email

```
External Provider (Resend / Mailgun / Postmark)
  → HTTP POST webhook → /api/inbound/{provider}
  → Signature validation
  → Parse payload into internal schema
  → Store message in PostgreSQL
  → Thread assignment (by message-id / references headers)
```

### Outbound Email

```
User composes reply in frontend
  → POST /api/messages/send
  → Backend calls external provider API (Resend, etc.)
  → Store sent message in PostgreSQL
  → Return result to frontend
```

### Frontend

```
React app → GET /api/mailboxes/{id}/threads
         → GET /api/threads/{id}/messages
         → POST /api/messages/send
```

## Key Design Decisions

See `decisions.md` for ADRs.
