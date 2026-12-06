---
name: backend-specialist
description: Use ONLY when working in backend/ on the FastAPI/Python service. Triggers: FastAPI routes, uvicorn, uv, pydantic, app/api, app/services, app/models, pytest, backend tests, mail ingestion/classification endpoints.
---

# Backend Specialist (GhisSmartMailAI)

## Structure
- Keep `app/api` thin; business logic in `app/services`.
- Shared config in `app/core`; DB/session in `app/db`; schemas/models in `app/models`.
- External integrations (Graph/MCP/LLM) behind service interfaces.

## API & Data
- Pydantic models for request/response; explicit status codes.
- Validate and normalize inputs at the boundary.
- Idempotent mail operations keyed by provider message id.
- Use UTC timestamps; store provider ids and sync cursors.

## Security & Config
- Secrets from env (`.env`/runtime), never hardcoded or logged.
- Least-privilege scopes for Graph; redact PII in logs.
- Constrain CORS to configured origins.

## Quality
- Type hints on public functions; small, testable units.
- Pytest for services/routes; mock external APIs.
- Run: `cd backend; uv run pytest`.
- Log structured events (operation, id, status, duration), no secrets.
