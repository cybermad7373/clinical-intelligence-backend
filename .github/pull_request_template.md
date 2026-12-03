## Task

- Task ID:
- Tracker / issue:
- Owner / reviewer:

## What changed

<!-- What, why, and the user-visible effect. -->

## Contract impact

- [ ] None
- [ ] OpenAPI (`/api/v1`)
- [ ] SSE events
- [ ] `cip-contracts` / `app/clinical/` mirror
- [ ] Environment variables (`.env.example` updated)
- [ ] Database migration

Details and version impact:

## Checks

- [ ] `ruff check .`
- [ ] `mypy app`
- [ ] `pytest`
- [ ] Tests cover the failure and partial paths
- [ ] Tenant scoping and audit added for new data paths
- [ ] No direct clinical source HTTP; all external data goes through MCP
- [ ] No secrets, credentials or PHI in the diff or logs

## Docs and tracker

- [ ] Root `docs/` updated if required
- [ ] Tracker status, actual end date and PR link updated
- [ ] `PROGRESS.md` / `HANDOFF.md` updated if the state changed
