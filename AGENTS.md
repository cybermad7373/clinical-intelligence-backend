# AGENTS.md - clinical-intelligence-backend

Read the workspace root `../AGENTS.md` first. This file adds backend-specific
rules. The root wins on boundaries, security and cross-repo sequencing; this file
wins on local commands and code conventions.

Last updated: 2026-12-04

## 1. Mission and ownership

The backend owns identity, authorisation policy, orchestration, the LLM adapter,
RAG, deterministic calculators, audit, conversations and tenant data. It is the
only component that may call the LLM or execute MCP tools.

Owner: Gopikasri. Reviewer: Dharshini. If the owner writes a change, Dharshini
approves.

## 2. Current state

- Branch `dev`; last merge: PR #1 "Backend Structure created successfully".
- The skeleton contains 17 tracked files. **Every one is 0 bytes.**
- There is no `pyproject.toml`, no populated `requirements.txt`, no tests, no CI,
  no Dockerfile and no Alembic setup.
- Do not describe or treat the service as implemented. BE-0.1 is the first
  implementation task.
- The working `.venv` and cache directories are local only; never commit them.

## 3. Boundaries (hard)

1. The backend never makes direct HTTP calls to clinical sources. All external
   data goes through an MCP tool.
2. The backend is the only caller of the LLM.
3. The backend applies policy and writes audit for every tool execution and
   write action.
4. Every tenant-scoped read and write carries `tenant_id`; PostgreSQL row-level
   security is a backstop, not the only check.
5. The backend never renders UI and never trusts client tenant or role claims.
6. Never log secrets, prompts containing PHI, tokens or raw credentials.
7. No feature may return content whose access was revoked.

`app/services/pubmed_service.py` is a scaffold placeholder. Do not add NCBI HTTP
calls there. The PubMed integration belongs to MCP `servers/s02_literature/`;
the backend calls it through the MCP client. If a temporary spike needs direct
access, it must be clearly marked, isolated and removed before the slice merges.

## 4. Layout

Current layout is in `README.md`. The target is in `../docs/ARCHITECTURE.md`
Part III, section 12.4. Add directories only with the task that needs them.

Planned modules and responsibilities:

| Module | Responsibility |
|---|---|
| `app/api/v1/` | Routes, SSE, RFC 7807 errors, request validation |
| `app/core/` | Config, security, policy engine, logging, exceptions |
| `app/orchestration/` | Intent, entity resolution, planner, executor, policy gate, streaming |
| `app/guardrails/` | Injection screen, citation lock, numeric fidelity, disclaimers |
| `app/llm/` | Provider interface, adapter, prompts, structured output, token ledger |
| `app/mcp/` | Registry, client, discovery, permissions, breakers, approval gate |
| `app/rag/` | Ingestion, parsing, chunking, embeddings, retrieval, citations |
| `app/clinical/` | Canonical models mirrored from `cip-contracts` |
| `app/audit/` | Append-only audit events |
| `app/observability/` | OpenTelemetry, metrics, traces |

## 5. Commands (after BE-0.1)

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -e ".[dev]"
uvicorn app.main:app --reload
ruff check .
ruff format --check .
mypy app
pytest
alembic upgrade head
alembic revision --autogenerate -m "describe change"
```

If a command does not exist yet, the scaffold task is missing. Do not invent a
different framework or command and do not commit a broken tool config.

## 6. Conventions

- Python 3.12, full type hints, async I/O for network and database work.
- Pydantic v2 models at every boundary. No untyped dicts crossing layers.
- Routers stay thin: validate, call a service, map errors. Business logic lives
  in services/orchestration.
- Configuration through `pydantic-settings`; never read `os.environ` directly in
  business code.
- Errors: RFC 7807 `application/problem+json` with `trace_id`. Never leak stack
  traces or secrets.
- SSE event names are fixed: `stage`, `plan`, `trace`, `token`, `citation`,
  `artifact`, `warning`, `approval_required`, `usage`, `done`, `error`.
- Idempotency: `Idempotency-Key` for plans, uploads and approvals. `429` with
  `Retry-After` for concurrency and budget limits.
- Pagination: cursor-based everywhere.
- Audit is append-only. Application code never updates or deletes audit rows.
- Telemetry: one span per tool call with server, tool, source, latency, status,
  cache hit and tenant. No PHI.
- The backend validates MCP tool arguments against the manifest JSON Schema
  before any network call.

## 7. Contracts

- Publishes OpenAPI 3.1 under `/api/v1`; the frontend generates its client from
  it. A breaking change needs a version and consumer update.
- Publishes the SSE event schema.
- Consumes MCP manifests and the universal response envelope.
- Imports `cip-contracts` when published. Until then, canonical models are
  mirrored in `app/clinical/` and must match MCP `shared/schemas/`.
- Never fork a shared model locally without updating the mirror.

## 8. Data and safety rules

- Missing source fields become "Not reported"; a failed source returns
  `partial: true` and a warning.
- Citations must resolve to a fetched record. Strip unmatched citations.
- LLM output is untrusted until guardrails validate it. Never let an uncited
  claim reach the user in a governed route.
- Derived values come from deterministic calculators with reference vectors, not
  from the LLM.
- Write actions require an approval token bound to the payload hash.
- Disclaimers are server-side and non-removable for pharmacovigilance and
  feasibility outputs.

## 9. Testing and definition of done

- `pytest` unit tests for logic; `respx` recorded fixtures for MCP/HTTP edges.
- Contract tests for OpenAPI and MCP schema compatibility.
- Negative authorisation matrix: every cross-tenant and cross-project access must
  fail.
- AI evaluation gates run in CI when prompts, models, retrievers or tool schemas
  change.
- Health endpoint and OpenAPI stay valid.
- Docs updated in root `docs/`; no design docs in this repo.

## 10. PR checklist

- [ ] Task ID in the title; branch from `dev`; PR under about 400 lines.
- [ ] Boundaries intact: no direct source HTTP, no UI, no client-side auth
      decisions.
- [ ] Tenant scoping and audit added for new data paths.
- [ ] Tests added; checks run (`ruff`, `mypy`, `pytest`).
- [ ] Contract impact stated (OpenAPI, SSE, cip-contracts, env vars).
- [ ] No secrets or PHI in code, logs or tests.
- [ ] Docs and tracker updated.

## 11. Read next

- `../docs/TRD.md` sections 1.1, 3-10, 14, 15.
- `../docs/ARCHITECTURE.md` Part III, section 12.4 and orchestration sections.
- `PROGRESS.md`, `HANDOFF.md`, `DECISIONS.md`, `DEVELOPMENT.md`.
- `../clinical-intelligence-project-tracker/data/tasks.json`.
