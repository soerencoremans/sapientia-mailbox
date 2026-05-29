# Architecture Decision Records

## ADR-001: Use external providers for mail transport

**Status:** Accepted

**Decision:** Delegate all SMTP/inbound mail handling to external providers (Resend, Mailgun, Postmark). Receive inbound mail via webhooks. Send outbound mail via provider HTTP APIs.

**Reason:** Building mail transport infrastructure (SMTP server, spam filtering, deliverability management) is a substantial engineering effort unrelated to the core product. External providers handle this reliably and cost-effectively at our scale.

---

## ADR-002: PostgreSQL as the single datastore

**Status:** Accepted

**Decision:** Use PostgreSQL for all persistent storage. No search engine, no cache layer in the MVP.

**Reason:** At the scale of a small organizational mailbox, PostgreSQL full-text search is sufficient. Adding Elasticsearch or Redis introduces operational complexity that is not warranted.

---

## ADR-003: Sanitize HTML on the backend before storage, and again on the frontend before render

**Status:** Accepted

**Decision:** Strip dangerous HTML (scripts, event handlers) when ingesting inbound email. The frontend should also apply sanitization before rendering HTML bodies.

**Reason:** Email HTML is hostile input. Defense in depth prevents XSS even if one sanitization layer is bypassed or misconfigured.
