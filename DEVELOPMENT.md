# DEVELOPMENT.md - clinical-intelligence-backend

Local setup and workflow for the backend. Read `AGENTS.md` first.

Last updated: 2026-12-04

## 1. Current state

The `dev` branch contains a structure-only skeleton. All committed source files
are empty. There is no installable project yet. Do BE-0.1 before trying to run
the service.

BE-0.1 acceptance:

- [ ] `pyproject.toml` (preferred) or a populated `requirements.txt`
- [ ] FastAPI app in `app/main.py` with `/health` and OpenAPI at `/docs`
- [ ] `pydantic-settings` config in `app/core/config.py`
- [ ] `ruff`, `mypy`, `pytest` configured and passing on the empty app
- [ ] `.env.example` with every variable name, no values
- [ ] `Dockerfile` for the Render deploy
- [ ] A first test for the health endpoint

BE-0.2 then adds CI: lint, type-check, test and Docker build on every PR.

## 2. Prerequisites

- Python 3.12
- Git
- Docker Desktop (for the local data plane and the container build)
- Corporate CA bundle for pip and TLS (never disable verification)

## 3. Setup

```powershell
cd D:\CIP\clinical-intelligence-backend
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -e ".[dev]"
Copy-Item .env.example .env
```

Start the local data plane from the workspace root when the task needs a database,
cache or object storage:

```powershell
cd ..
docker compose up -d
docker compose ps
```

Run:

```powershell
uvicorn app.main:app --reload
```

Open `http://localhost:8000/docs` and `http://localhost:8000/health`.

## 4. Commands

| Purpose | Command |
|---|---|
| Install (editable, dev extras) | `pip install -e ".[dev]"` |
| Run API | `uvicorn app.main:app --reload` |
| Lint | `ruff check .` |
| Format check | `ruff format --check .` |
| Format | `ruff format .` |
| Types | `mypy app` |
| Tests | `pytest` |
| Tests with coverage | `pytest --cov=app --cov-report=term-missing` |
| Migrations | `alembic upgrade head` |
| New migration | `alembic revision --autogenerate -m "describe change"` |
| Docker build | `docker build -t cip-backend .` |

If a command is missing, the scaffold task has not landed. Add it through the
task, not as an unreviewed side change.

## 5. Environment

Known variable families from the deployment docs. Add new names to `.env.example`
in the same PR.

| Variable | Purpose | Local default |
|---|---|---|
| `CIP_PROFILE` | `p0` or `p1` adapter profile | `p0` |
| `CIP_MCP_TRANSPORT` | `inproc` (P0) or `http` (P1) | `inproc` |
| `CIP_APP_DB_URL` | Application database (pooler in P0) | local Postgres |
| `CIP_APP_DB_DIRECT_URL` | Direct URL for migrations (CI only) | local Postgres |
| `CIP_REFERENCE_DB_URL` | Public reference database | local Postgres |
| `CIP_UPSTASH_REDIS_URL` | Cache and rate limits | `redis://localhost:6379` |
| `CIP_ALLOWED_ORIGINS` | CORS allow-list | `http://localhost:5173` |
| `CIP_OIDC_ISSUER` | Identity provider issuer | empty in S0 |
| `CIP_OIDC_AUDIENCE` | Token audience | empty in S0 |
| `CIP_LLM_PROVIDER` | LLM adapter | empty until Q10 |
| `CIP_LLM_MODEL` | Pinned model | empty until Q10 |
| `CIP_LLM_API_KEY` | LLM secret | never commit |
| `CIP_JOBS_TOKEN` | Internal job trigger | random local value |

MCP source credentials (`CIP_NCBI_API_KEY`, etc.) belong to the MCP repository,
not the backend. The backend reaches them through the MCP tool layer.

Never put a value in `.env.example`. Never commit `.env`.

## 6. Database and migrations

- PostgreSQL 16 with pgvector locally; two Supabase projects in P0.
- SQLAlchemy models; Alembic migrations; expand-then-contract with zero downtime.
- Every tenant table has `tenant_id` and row-level security.
- Migrations run from GitHub Actions in deployment, not from the office network
  when Postgres ports are blocked.
- Audit tables are append-only; revoke update/delete from the application role.

## 7. Tests

- Unit tests for services, planners, guardrails and calculators.
- `respx` recorded fixtures for MCP and external HTTP edges (the MCP client is
  the only external edge).
- Contract tests for OpenAPI and MCP manifests.
- Negative authorisation matrix for cross-tenant and cross-project access.
- AI evaluation gates when prompts, models, retrievers or tool schemas change.
- Never call live clinical sources from unit tests.

## 8. Docker and deployment

- Target: Render Free (Docker) for P0; `uvicorn app.main:app --host 0.0.0.0
  --port $PORT`.
- Non-root container user.
- Health check endpoint.
- No secrets in the image; inject at runtime.
- Keep memory within the Render free instance; move heavy work to GitHub Actions.

## 9. Troubleshooting

| Symptom | Cause | Action |
|---|---|---|
| `ModuleNotFoundError: app` | Package not installed | `pip install -e ".[dev]"` from the repo root |
| TLS error during pip install | Corporate proxy | Configure the CA bundle; do not disable verification |
| Database connection refused | Local stack not running or port blocked | `docker compose ps`; run migrations in Actions if the port is blocked |
| CORS error from the frontend | `CIP_ALLOWED_ORIGINS` | Add `http://localhost:5173` |
| Empty `/docs` | App not configured | Complete BE-0.1 |

## 10. Definition of done

- Endpoint works locally and has tests.
- `ruff`, `mypy` and `pytest` pass.
- Tenant scoping and audit are present for new data paths.
- Contract impact is documented.
- Docs and tracker updated.
- No secrets or PHI in the diff.
