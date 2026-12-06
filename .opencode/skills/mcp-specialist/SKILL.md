---
name: mcp-specialist
description: Use ONLY when working in mcp-servers/ (Outlook/Microsoft Graph MCP). Triggers: MCP tools, Graph API, Outlook integration, mcp-servers/outlook, mail list/read/send/reply, AZURE_* env, tokens.
---

# MCP Specialist (GhisSmartMailAI)

## Tool Design
- Expose narrow, well-named tools with clear input/output schemas.
- Return normalized mail objects (id, threadId, from, subject, body, receivedAt, flags).
- Separate read tools from state-changing tools (send/reply/move).

## Auth & Security
- Use Microsoft Graph app credentials from env (`AZURE_TENANT_ID`, `AZURE_CLIENT_ID`, `AZURE_CLIENT_SECRET`, `OUTLOOK_USER_ID`).
- Never log secrets, tokens, or full sensitive payloads.
- Least-privilege Graph permissions; validate mailbox/user scope.

## Reliability
- Handle 429/throttling with backoff + retry; respect Retry-After.
- Set timeouts; surface actionable errors (auth, permission, not found).
- Make operations idempotent where possible; log tool, status, duration.

## Testing
- Mock Graph responses for unit tests.
- Verify pagination/filtering and error paths before wiring to backend.
