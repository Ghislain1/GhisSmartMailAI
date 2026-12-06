---
name: frontend-specialist
description: Use ONLY when working in frontend/ on the React/Vite/TypeScript UI. Triggers: React components, Vite, tsx, frontend/src, inbox UI, settings page, npm run dev/build/typecheck.
---

# Frontend Specialist (GhisSmartMailAI)

## Structure
- Keep `src/` organized by feature (inbox, mail, settings, api).
- Separate data fetching/client logic from presentational components.
- Define shared TypeScript types for API responses.

## UI Behavior
- Handle loading, empty, error, and success states explicitly.
- Confirm destructive or send actions (reply send requires explicit confirm).
- Render mail HTML safely; sanitize/untrusted content before display.

## Code Quality
- Strict typing; avoid `any`. Prefer small components/hooks.
- Accessible markup: labels, keyboard navigation, semantic buttons/links.
- No new deps without need; keep bundle lean.

## Verify
- `cd frontend; npm run typecheck`
- `cd frontend; npm run build`
- Keep API base URL in env (`VITE_API_BASE_URL`), not hardcoded.
