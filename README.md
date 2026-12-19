# DevPulse

**AI-assisted engineering intelligence for GitHub repositories.**

DevPulse is an early-stage open-source backend project exploring how repository
activity, pull request analysis, and AI-assisted insights can help engineering
teams understand and improve their codebases. The long-term direction is a
modular monolith with clear domain boundaries.

> **Status:** Early development. The API currently exposes a health check,
> environment-based application settings, and an asynchronous PostgreSQL session
> layer. The product capabilities below are planned and are not implemented yet.

## Current capabilities

- FastAPI application with a `GET /health` endpoint.
- Application name, environment, and database URL settings loaded from
  environment variables or a local `.env` file.
- Asynchronous SQLAlchemy engine and session factory for PostgreSQL.
- Local PostgreSQL service defined with Docker Compose.
- Automated tests for the health endpoint, settings behavior, and database
  connectivity.
- GitHub Actions workflow running tests, linting, formatting, and type checks.

## Planned capabilities

- Connect GitHub repositories and receive repository events through webhooks.
- Analyze pull requests asynchronously and return structured code review
  findings.
- Track repository activity and engineering health metrics.
- Search source code and documentation with retrieval-augmented generation
  (RAG).
- Generate periodic engineering reports based on repository data and analysis.
- Send notifications through integrations such as email or Telegram.

AI-generated findings are intended to assist developers, include relevant
context, and remain reviewable by a human.

## Technology

### In use

- Python 3.12 (minimum declared version: 3.12.3)
- FastAPI and Pydantic Settings
- SQLAlchemy 2.x with asyncpg for asynchronous PostgreSQL access
- PostgreSQL 18 and Docker Compose for local development
- `uv` for project dependencies, lockfile, and virtual environment
- Ruff for linting and formatting
- mypy for static type checking
- pytest for automated tests
- GitHub Actions for CI

### Planned

- Alembic for database migrations
- Redis and Celery for background jobs and caching
- HTTPX for asynchronous HTTP integrations
- OpenAI API and PostgreSQL vector search for AI-assisted analysis and RAG
- OpenTelemetry and Prometheus for observability

Planned technologies may change as implementation needs become clearer.

## Getting started

### Prerequisites

- Python 3.12.3 or newer within the supported 3.12 series
- [`uv`](https://docs.astral.sh/uv/)
- Docker with Compose for the local PostgreSQL database

### Install dependencies

From the repository root, create and synchronize the project environment:

```bash
uv sync
```

### Start the database

Start the local PostgreSQL container on port `5432`:

```bash
docker compose up -d db
```

The default `DATABASE_URL` already points to this container. Stop it with
`docker compose down`; add `-v` to also remove the stored database volume.

### Configure the application

The application works with its default settings, including the default
database URL that matches `compose.yml`. To override settings locally, copy the
example file and edit the values:

```bash
cp .env.example .env
```

Currently recognized settings are `APP_NAME`, `APP_ENV`, and `DATABASE_URL`.
The other entries in `.env.example` are placeholders for planned integrations
and are not read by the application yet. Keep secrets in your local `.env`; it
is excluded from version control.

### Run the API

```bash
uv run uvicorn devpulse.main:app --app-dir src --reload
```

Open <http://127.0.0.1:8000/health> to check the health endpoint and
<http://127.0.0.1:8000/docs> to explore the generated OpenAPI documentation.
Stop the development server with `Ctrl+C`.

## Quality checks

Run the project checks from the repository root:

```bash
uv run pytest
uv run ruff check .
uv run ruff format --check .
uv run mypy src/devpulse
```

`uv run pytest` includes a database connectivity test, so start PostgreSQL
first with `docker compose up -d db`.

GitHub Actions runs the same checks on pushes and pull requests and provisions
a PostgreSQL service container for the test run.

## Roadmap

1. **Foundation:** API skeleton, configuration, database access, migrations,
   and authentication.
2. **GitHub integration:** repository management, GitHub API client, and
   verified webhooks.
3. **Asynchronous processing:** background jobs, retries, idempotency,
   caching, and rate limiting.
4. **AI-assisted analysis:** structured pull request reviews and usage
   tracking.
5. **Repository search and reports:** embeddings, vector search, RAG, and
   engineering reports.
6. **Production readiness:** broader automated tests, CI/CD, deployment
   documentation, and observability.

This roadmap is directional, not a delivery commitment. Items will be
identified as complete only after implementation and verification.

## Contributing

Contributions and feedback are welcome. See [AGENTS.md](AGENTS.md) for the
current development commands and contributor guidance. Please keep changes
focused, add or update tests when behavior changes, and do not commit secrets.

## License

No license has been selected yet. Until a license is added, all rights are
reserved by the copyright holder.
