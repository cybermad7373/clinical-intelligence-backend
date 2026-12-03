# PROGRESS.md - clinical-intelligence-backend

Last updated: 2026-12-04
Owner: Gopikasri
Task source of truth: `../clinical-intelligence-project-tracker/data/tasks.json`

## Snapshot

| Item | State |
|---|---|
| Branch | `dev` |
| Last merge | PR #1, "Backend Structure created successfully" |
| Runnable service | No |
| Tested code | None |
| CI | None |
| Dockerfile | None |
| Migrations | None |
| Committed source files | 17 files, all 0 bytes |

## S0 tasks

| ID | Task | Tracker | Actual |
|---|---|---|---|
| BE-0.1 | Scaffold FastAPI: pyproject, ruff, mypy, pytest, Dockerfile | Not started | Not started; directory skeleton only |
| BE-0.2 | Backend CI: lint, tests, Docker build | Not started | Not started; blocked by BE-0.1 |
| BE-0.3 | Hello-world FastMCP server called from Python | Not started | Not started; Dharshini owns it |

BE-0.1 is the critical path: the frontend cannot integrate and the MCP client
cannot be exercised until the backend runs.

## What exists

```text
app/
  main.py
  api/routes/{assistant,conversations,literature}.py
  core/{config,database}.py
  llm/{model,prompts}.py
  rag/{chunking,document_loader,embeddings,retrieval}.py
  services/{assistant_service,literature_service,pubmed_service}.py
requirements.txt
README.md
```

All of the above are empty placeholders. Treat them as directory intent only.

## Next

1. BE-0.1: add `pyproject.toml` (or populated `requirements.txt`), config, app
   entry point, `/health`, tooling, `.env.example`, Dockerfile, first test.
2. BE-0.2: CI with ruff, mypy, pytest and Docker build.
3. Add the MCP client boundary and a contract test against the manifest schema.
4. Wire the first literature endpoint to MCP s02, not to PubMed directly.

## Blockers and risks

| Item | Impact | Mitigation |
|---|---|---|
| Empty skeleton | No runnable service | BE-0.1 first |
| MCP repo empty | No tool to call | MCP-0.2 parallel |
| Q10 LLM route open | Cannot build the LLM adapter | Keep the adapter interface provider-neutral |
| Q7 contact email open | MCP cannot register source keys | Escalate to programme manager |
| Corporate network blocks DB ports | Local migrations fail | Run migrations in GitHub Actions |

## Update protocol

Update this file at the end of every session: state, S0 rows, next actions and
blockers. Then update the tracker. Keep detail out of this file; link the task or
PR instead.
