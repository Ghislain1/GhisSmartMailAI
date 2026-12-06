---
description: Run quick local checks for backend and frontend.
---

Run these checks from the repo root (Windows PowerShell):

1) Backend (FastAPI, uv):
- `cd backend`
- `uv run pytest`

2) Frontend (Vite + TS):
- `cd frontend`
- `npm run typecheck`
- `npm run build`

Report pass/fail and the first failing command output summary.
