# Requirements - GhisSmartMailAI

## Overview
GhisSmartMailAI is a smart email assistant that connects to Outlook, classifies and summarizes mail, drafts replies, and automates workflows. This document defines minimum functional and non-functional requirements across the 4 main project folders.

**Scope folders:** `backend/`, `frontend/`, `mcp-servers/`, `n8n/`  
**Total features:** 24 (6 per folder)

---

## 1. Backend (`backend/`) - FastAPI Service

### BE-01 User & Tenant Configuration
- **Priority:** High
- **Description:** Store and manage tenant/user settings (mailbox identity, timezone, language, automation level).
- **Acceptance:** CRUD API for settings; values validated; defaults applied from `.env`.

### BE-02 Outlook Mail Ingestion
- **Priority:** High
- **Description:** Ingest emails from Outlook via MCP/Graph integration (on-demand sync + scheduled pull).
- **Acceptance:** Endpoint triggers sync; new mails persisted with message id, sender, subject, body, received_at; duplicates ignored.

### BE-03 Mail Classification
- **Priority:** High
- **Description:** Classify each email into categories (e.g., action-required, info, newsletter, spam/phishing-suspect, meeting).
- **Acceptance:** Classification result stored per mail with label and confidence score; configurable label set.

### BE-04 Priority & Urgency Scoring
- **Priority:** High
- **Description:** Compute priority score based on sender importance, keywords, deadlines, and user rules.
- **Acceptance:** Each mail receives priority (low/med/high) and numeric score; rules are configurable.

### BE-05 AI Summary & Key Points
- **Priority:** High
- **Description:** Generate a short summary and extracted action items for each email/thread.
- **Acceptance:** Summary and action items stored and returned via API; handles long/HTML mails.

### BE-06 Reply Draft Generation
- **Priority:** Medium
- **Description:** Generate context-aware reply drafts with selectable tone (formal/neutral/friendly).
- **Acceptance:** Draft endpoint returns editable draft text; never auto-sends without explicit user action.

---

## 2. Frontend (`frontend/`) - React/Vite Web App

### FE-01 Authentication & Session Handling
- **Priority:** High
- **Description:** Provide secure sign-in flow and session state for accessing the dashboard.
- **Acceptance:** Unauthenticated users see login; authenticated users reach inbox view; logout clears session.

### FE-02 Inbox Dashboard
- **Priority:** High
- **Description:** Display synced emails with sender, subject, preview, time, category, and priority.
- **Acceptance:** Paginated/sortable list; loading/empty/error states; updates after sync.

### FE-03 Mail Detail & AI Insights Panel
- **Priority:** High
- **Description:** Show full mail content alongside AI summary, action items, and classification.
- **Acceptance:** Selecting a mail opens detail view; summary/action items visible; HTML content rendered safely.

### FE-04 Filters & Search
- **Priority:** Medium
- **Description:** Filter and search mails by category, priority, date range, sender, and free text.
- **Acceptance:** Combined filters work client-side or via API; result count shown; clear-filters action.

### FE-05 Reply Draft Editor
- **Priority:** High
- **Description:** UI to generate, edit, copy, and (when enabled) send a reply draft.
- **Acceptance:** User can pick tone, regenerate draft, edit text, and confirm before send; send action requires explicit confirmation.

### FE-06 Settings Page
- **Priority:** Medium
- **Description:** Manage user preferences (language, categories/rules, sync interval, automation toggles).
- **Acceptance:** Settings load/save via backend; validation errors shown inline; changes persist after reload.

---

## 3. MCP Servers (`mcp-servers/`) - Outlook MCP Integration

### MCP-01 Outlook Authentication (Microsoft Graph)
- **Priority:** High
- **Description:** Authenticate via Azure app credentials (tenant/client/secret) for configured mailbox.
- **Acceptance:** Valid credentials produce token; missing/invalid config returns clear error; secrets never logged.

### MCP-02 List & Read Messages
- **Priority:** High
- **Description:** Expose tools to list mailbox messages and fetch full message content/metadata.
- **Acceptance:** Supports pagination and basic filters (unread, since date); returns normalized mail schema.

### MCP-03 Send & Reply Messages
- **Priority:** High
- **Description:** Expose tools to send a new mail and reply to an existing message.
- **Acceptance:** Requires explicit payload (to, subject, body); confirms message id on success; handles Graph errors gracefully.

### MCP-04 Mail State Operations
- **Priority:** Medium
- **Description:** Expose tools to mark read/unread, move, and categorize/flag messages.
- **Acceptance:** State changes reflected in Outlook; idempotent where possible; errors surfaced with actionable messages.

### MCP-05 Attachment Handling
- **Priority:** Medium
- **Description:** List and download attachments metadata/content for a message.
- **Acceptance:** Attachment names, sizes, types returned; download respects size limits; unsafe types flagged.

### MCP-06 Reliability, Limits & Logging
- **Priority:** Medium
- **Description:** Implement rate-limit/backoff handling, timeouts, and structured audit logs for MCP tool calls.
- **Acceptance:** Retries with backoff on throttling; configurable timeout; logs include tool name, status, duration (no secrets/PII leakage).

---

## 4. n8n (`n8n/`) - Workflow Automation

### N8N-01 New-Mail Triage Workflow
- **Priority:** High
- **Description:** Workflow triggers on new mail, calls backend/MCP for classification, and routes by category.
- **Acceptance:** Trigger fires for new messages; category determines branch; execution trace visible in n8n.

### N8N-02 High-Priority Notification
- **Priority:** High
- **Description:** Notify user (Teams/Slack/email) when a high-priority or action-required mail arrives.
- **Acceptance:** Notification contains sender, subject, priority, and link/reference; no duplicate alerts for same message.

### N8N-03 Auto-Label/Move Workflow
- **Priority:** Medium
- **Description:** Automatically apply Outlook folder/category based on classification and rules.
- **Acceptance:** Matching mails moved/labeled; rule mapping configurable; failures retried and logged.

### N8N-04 Daily Digest Workflow
- **Priority:** Medium
- **Description:** Scheduled workflow that compiles a daily digest of unread/action items and sends summary.
- **Acceptance:** Runs on schedule; digest includes counts, top priorities, pending actions; empty-day handled.

### N8N-05 Reply Draft Approval Flow
- **Priority:** Medium
- **Description:** Workflow that requests human approval before sending an AI-generated reply.
- **Acceptance:** Draft sent for approval; send occurs only on explicit approve; rejection stops flow.

### N8N-06 Error Handling & Monitoring Workflow
- **Priority:** Medium
- **Description:** Centralized error workflow for failed executions with alerting and retry guidance.
- **Acceptance:** Failed runs trigger alert with workflow name, error, timestamp; retry/disable instructions documented.

---

## Cross-Cutting Non-Functional Requirements
- **Security:** Secrets in env/secret store only; least-privilege Graph scopes; no PII/secrets in logs.
- **Privacy:** Process only configured mailbox data; data retention configurable.
- **Reliability:** Idempotent mail processing by message id; retries with backoff for external calls.
- **Observability:** Structured logs, health checks, and workflow execution status.
- **Testability:** Backend pytest coverage for core services; frontend typecheck/build pass; workflow test runs documented.

## Milestone Suggestion
- **M1 (MVP):** BE-01..BE-05, FE-01..FE-03, MCP-01..MCP-02, N8N-01.
- **M2:** BE-06, FE-04..FE-06, MCP-03..MCP-05, N8N-02..N8N-04.
- **M3:** MCP-06, N8N-05..N8N-06, hardening & observability.
