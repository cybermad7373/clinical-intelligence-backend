# HANDOFF.md - clinical-intelligence-backend

Last updated: 2026-12-04
Owner: Gopikasri
Next session: complete BE-0.1, then BE-0.2

## Where we are

- `dev` has a structure-only skeleton merged from PR #1.
- Every committed source file is empty. The service does not import or run.
- No tooling, CI, Dockerfile, migrations or tests exist.
- The frontend is scaffolded and waiting for a real API contract.

## What to do next

1. BE-0.1: create `pyproject.toml` with FastAPI, pydantic-settings, SQLAlchemy,
   Alembic, pytest, ruff and mypy; add `app/main.py`, `/health`, config and a
   health test; add `.env.example` and a Dockerfile.
2. BE-0.2: CI on every PR - ruff, mypy, pytest, Docker build.
3. Add the MCP client interface with a manifest-schema validation test.
4. Add the first `/api/v1/literature/search` endpoint that calls MCP s02; never
   call PubMed directly.
5. Update the tracker and root `PROGRESS.md`.

## Commands

```powershell
cd D:\CIP\clinical-intelligence-backend
git status
git pull --ff-only
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -e ".[dev]"
uvicorn app.main:app --reload
ruff check .
mypy app
pytest
```

If `pip install -e ".[dev]"` fails because there is no `pyproject.toml`, that is
the expected state before BE-0.1.

## Gotchas

- Do not add PubMed HTTP calls to `app/services/pubmed_service.py`. The production
  path is MCP `s02_literature`.
- Do not commit `.venv`, `__pycache__`, `.mypy_cache`, `.pytest_cache` or
  `.ruff_cache`.
- Do not add SQLAlchemy models before the first contract is agreed; mirrored
  `cip-contracts` models belong in `app/clinical/`.
- Keep the LLM adapter provider-neutral until Q10 is decided.
- Run migrations through GitHub Actions if the office network blocks Postgres.
- Render Free needs a Dockerfile and a `/health` check; memory is limited.

## Open questions

| ID | Question | Owner | Needed by |
|---|---|---|---|
| Q7 | Shared contact email | Programme manager | Week 1 |
| Q9 | InfoSec approval and allowed data classes | IT / CISO | Before Wave 2 |
| Q10 | LLM route and pinned model | Architecture lead | 2027-01-15 |

## Session log

| Date | Session | Result |
|---|---|---|
| 2026-12-04 | Agent operating files | Added AGENTS/CLAUDE/DEVELOPMENT/PROGRESS/DECISIONS/HANDOFF, filled README and added the PR template; no code change |
