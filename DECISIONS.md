# DECISIONS.md - clinical-intelligence-backend

Backend-specific decisions. Platform decisions are in the root `DECISIONS.md`
(and `../clinical-intelligence-project-tracker/docs/07-decisions-and-open-questions.md`).
Add a row; never rewrite history. Statuses: Accepted, Superseded, Proposed.

## Local decisions

| ID | Date | Decision | Status | Rationale |
|---|---|---|---|---|
| B1 | 2026-12-04 | FastAPI + Pydantic v2 + SQLAlchemy + Alembic on Python 3.12 | Accepted | Platform standard; async, typed, migrations |
| B2 | 2026-12-04 | Modular monolith, not microservices | Accepted | ADR-01; extract only when scale or ownership demands |
| B3 | 2026-12-04 | All external data goes through MCP tools; no direct source HTTP in the backend | Accepted | ADR-02 and TRD 1.1 |
| B4 | 2026-12-04 | SSE, not WebSocket, for conversation streaming | Accepted | ADR-05; simpler, proxy-friendly, resumable |
| B5 | 2026-12-04 | RFC 7807 problem-details with `trace_id`; fixed SSE event names | Accepted | One error and stream contract for the frontend |
| B6 | 2026-12-04 | Tenant scoping in application code plus PostgreSQL RLS | Accepted | Defence in depth; cross-tenant access must fail |
| B7 | 2026-12-04 | P0 runs MCP in-process (`CIP_MCP_TRANSPORT=inproc`); P1 uses HTTP with mTLS | Accepted | D19; Render Free capacity |
| B8 | 2026-12-04 | The merged empty skeleton is structure only, not implemented functionality | Accepted | Prevents agents and reviewers assuming working code |
| B9 | 2026-12-04 | `app/services/pubmed_service.py` is a placeholder; production PubMed access lives in MCP `s02_literature` | Accepted | Keeps the integration boundary intact |
| B10 | 2026-12-04 | The frontend consumes a generated TypeScript client from the OpenAPI schema | Accepted | Prevents hand-maintained API drift |
| B11 | 2026-12-04 | Audit rows are append-only and written for every tool execution and write action | Accepted | AC-8 and 21 CFR Part 11 principles |

## Inherited decisions that shape this repo

| ID | Decision |
|---|---|
| D3 | Cross-server workflows live in the backend, not in MCP |
| D14 / A5 | Product docs stay in root `docs/`; only operating files live here |
| D16 | Free-only P0: Render Free, Supabase Free, Upstash Free |
| D19 | In-process MCP in P0, HTTP deployables in P1 |
| D20 | Heavy jobs run on GitHub Actions |
| D22 | P0 holds public data and synthetic documents only |

## Open questions affecting the backend

| ID | Question | Impact |
|---|---|---|
| Q7 | Shared contact email | MCP keys and User-Agent contact; indirect blocker |
| Q9 | InfoSec approval and allowed data classes | Any non-public data path |
| Q10 | LLM route and pinned model | LLM adapter, embedding dimension, privacy posture |

## Template

```markdown
| B12 | YYYY-MM-DD | What was decided | Accepted | Why |
```
