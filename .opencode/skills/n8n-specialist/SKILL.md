---
name: n8n-specialist
description: Use ONLY when working in n8n/ workflows or automation. Triggers: n8n workflows JSON, triggers, webhooks, credentials, docker/n8n, mail triage/notification/digest automation.
---

# n8n Specialist (GhisSmartMailAI)

## Workflow Design
- Structure: trigger -> fetch/normalize -> AI/backend call -> route -> action -> notify.
- Keep workflows small; split by concern (triage, notify, digest, errors).
- Dedupe by Outlook message id to ensure idempotency.

## Reliability
- Add error workflow/branch; capture workflow name, error, timestamp.
- Use retries with backoff for transient API failures.
- Guard against duplicate notifications (store processed ids).

## Security & Config
- Store secrets in n8n credentials or env vars; never hardcode in JSON.
- Limit webhook exposure; validate incoming payloads.
- Use least-privilege accounts for Outlook/Teams/Slack actions.

## Operations
- Document required credentials/env in `n8n/` README or workflow notes.
- Test with sample payloads; verify happy path and failure path.
- Keep workflow names/descriptions aligned with `docs/requirements.md` (N8N-xx).
