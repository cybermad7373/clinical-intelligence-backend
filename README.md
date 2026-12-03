# Clinical Intelligence Platform - Backend

FastAPI service for the Clinical Intelligence Platform (CIP). The backend owns
identity, policy, orchestration, the LLM adapter, RAG, deterministic calculators,
audit and tenant data.

Owner: Gopikasri. Reviewer: Dharshini.

## Status

S0 scaffold in progress. The `dev` branch contains a directory skeleton whose
committed source files are empty placeholders. It is not runnable yet. BE-0.1
adds the project tooling, configuration and a working FastAPI entry point.

See [PROGRESS.md](PROGRESS.md) for the live state and [HANDOFF.md](HANDOFF.md)
for the next actions.

## Boundaries

- The backend is the only caller of the LLM and of MCP tools.
- It applies policy, writes audit and scopes every query by tenant.
- It never renders UI and never calls a clinical source directly. All external
  data goes through an MCP tool.
- It never trusts client-provided tenant or authorisation claims.

Full rules: [AGENTS.md](AGENTS.md), root `../AGENTS.md`, TRD section 1.1.

## Stack

Python 3.12, FastAPI, Pydantic v2, SQLAlchemy, Alembic, Arq/Celery,
OpenTelemetry, pytest, ruff, mypy.

## Current layout

```text
app/
  main.py
  api/routes/
    assistant.py  conversations.py  literature.py
  core/
    config.py  database.py
  llm/
    model.py  prompts.py
  rag/
    chunking.py  document_loader.py  embeddings.py  retrieval.py
  services/
    assistant_service.py  literature_service.py  pubmed_service.py
requirements.txt
README.md
```

The target architecture (identity, orchestration, guardrails, mcp, audit,
observability, migrations, tests) is in `../docs/ARCHITECTURE.md` Part III,
section 12.4. Add a module only when a task needs it.

`app/services/pubmed_service.py` is a placeholder. Direct PubMed calls are not
the production path; the production path is MCP server `s02_literature`.

## Quick start (after BE-0.1)

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -e ".[dev]"
Copy-Item .env.example .env
uvicorn app.main:app --reload
```

Open `http://localhost:8000/docs` and `http://localhost:8000/health`.

The local data plane (PostgreSQL, OpenSearch, Redis, MinIO) runs from the
workspace root:

```powershell
cd ..
docker compose up -d
```

## API surface (target)

REST under `/api/v1`, OpenAPI 3.1, SSE for conversation streams. The full list is
in `../docs/TRD.md` section 8. The v0.1 slice needs health, literature search,
publication detail, conversations/messages (SSE) and citations.

## Testing

Once BE-0.1 lands:

```powershell
ruff check .
mypy app
pytest
```

Recorded-fixture tests for external calls; negative authorisation matrix for
tenant and project access; contract tests for OpenAPI and MCP schemas.

## Documentation

- Architecture: `../docs/ARCHITECTURE.md`
- Requirements: `../docs/TRD.md`, `../docs/BRD.md`
- Source catalogue and keys: `../clinical-intelligence-project-tracker/docs/03-base-urls-and-api-keys.md`
- Build plan and decisions: `../clinical-intelligence-project-tracker/docs/06-build-plan.md`, `07-decisions-and-open-questions.md`
- Team guide: `../clinical-intelligence-project-tracker/docs/team-guide/index.html`

Operating files: [AGENTS.md](AGENTS.md), [CLAUDE.md](CLAUDE.md),
[DEVELOPMENT.md](DEVELOPMENT.md), [PROGRESS.md](PROGRESS.md),
[DECISIONS.md](DECISIONS.md), [HANDOFF.md](HANDOFF.md).
