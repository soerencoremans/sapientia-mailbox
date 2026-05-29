# Backend

FastAPI application for Sapientia Mail.

## Structure

```
app/
├── api/            # Route handlers
├── core/           # Config and shared utilities
├── db/             # Database session and engine setup
├── models/         # SQLAlchemy ORM models
├── repositories/   # Database query logic
├── schemas/        # Pydantic request/response schemas
├── services/       # Business logic
└── main.py         # Application entry point
alembic/            # Migration scripts
alembic.ini         # Alembic configuration
```

## Setup

### 1. Create a virtual environment

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

### 2. Configure environment

Copy `.env.example` to `.env` and fill in your values:

```bash
cp .env.example .env
```

The application accepts either a single connection URL:

```env
NEONDB_MAIL_URL=postgresql://user:password@host/dbname?sslmode=require
```

Or individual Postgres variables (matching the existing Neon `.env` format):

```env
POSTGRES_USER=
POSTGRES_PASSWORD=
POSTGRES_DB=
DB_HOST=
DB_PORT=5432
DB_SSL_QUERY=sslmode=require&channel_binding=require
```

`NEONDB_MAIL_URL` takes precedence if both are set.

### 3. Run migrations

```bash
alembic upgrade head
```

### 4. Start the development server

```bash
uvicorn app.main:app --reload
```

The API is available at `http://localhost:8000`.

## Migrations

Generate a new migration after changing models:

```bash
alembic revision --autogenerate -m "description"
alembic upgrade head
```

Roll back one step:

```bash
alembic downgrade -1
```

## Endpoints

| Method | Path | Description |
|--------|------|-------------|
| POST | `/webhooks/resend/inbound` | Receive inbound email webhook from Resend |

## Docker

```bash
docker compose up
```

The `docker-compose.yml` runs the backend and a local PostgreSQL instance. For production, set `NEONDB_MAIL_URL` via the environment instead of the bundled Postgres service.
