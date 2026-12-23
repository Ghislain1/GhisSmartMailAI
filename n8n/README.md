# n8n workflow: GhisSmartMailAI

`workflows/ghis-smart-mail-ai.json` is one importable n8n workflow that covers N8N-01 to N8N-06 from `docs/requirements.md`. Node names and notes on the canvas are in German. Every node has a sticky note with its requirement number and a short explanation.

More about the solution, in German:

- [GhisSmartMailAI-Antworten.md](GhisSmartMailAI-Antworten.md) answers N8N-01 to N8N-06 one by one.
- [GhisSmartMailAI-Praesentation.html](GhisSmartMailAI-Praesentation.html) is an interactive presentation. GitHub shows only its source, so download it and open it in a browser.

| Requirement | Where in the workflow |
| --- | --- |
| N8N-01 New-mail triage | Outlook trigger (every 5 minutes), one execution per mail, AI classification, rule-based priority, routing by category |
| N8N-02 High-priority notification | Email for every `action-required` mail, and for `meeting` and `info` mails with high priority |
| N8N-03 Auto-label/move | Sets an Outlook category; moves the mail only if a folder is configured |
| N8N-04 Daily digest | Every day at 07:30 (Europe/Berlin), or at any time through the start form |
| N8N-05 Reply approval | Sends a reply only after "Senden" is chosen in a form; the draft expires after 3 days |
| N8N-06 Error handling | Error trigger in the same workflow, sends an email with workflow, node, error, time and retry steps |

## Setup

1. Import the JSON file into n8n.
2. Run the node "Einmalig ausführen" once. It creates the data table `ghis_mails`.
3. Select a Microsoft Outlook OAuth2 credential in every Outlook node.
4. Select an Anthropic credential in "KI-Modell", or replace that node with another chat model and connect it to both AI nodes.
5. In "Konfiguration", set at least `config.postfach` (the address the mailbox sends from) and `config.benachrichtigungAn`. The workflow stops with an error while these are placeholders.
6. Activate the workflow. If an older version of it is already active in the same n8n, deactivate that one first. Otherwise every mail is processed twice.

No secrets or environment variables are stored in the JSON file.

## Start the digest by link

While the workflow is active, `/form/ghis-start` on your n8n address (for example `http://localhost:5678/form/ghis-start`) opens a form that sends the daily digest right away.

The form has no login. Anyone who can reach the address can trigger the digest email, which always goes to `config.benachrichtigungAn`. If your n8n is reachable from the internet, protect the form or disable (do not delete) the node "Start per Link". The node "Welcher Auslöser?" refers to it.

## Good to know

- **Backend and MCP server are not called.** The backend serves sample mails only (`/api/mails`) and does not classify them, and the Outlook MCP server runs over stdio. Classification and scoring therefore run inside n8n, and mail access uses n8n's Outlook node.
- **Mail content goes to the AI provider** (sender, subject and up to 12,000 characters of text). The data table stores metadata, summary and action items, not the body, and deletes entries after 90 days. n8n's own execution history does contain mail content; its retention is an n8n setting.
- **Approval links** point to the address of the n8n instance. They only work where that address is reachable.
- **Duplicates** are prevented by the internet message id, which stays the same when a mail is moved.
- **If Outlook itself fails**, the error email cannot be sent either.

## Retry and disable

Open the failed execution, fix the cause, then choose "Retry" in the execution list. If "Antwort senden" failed, check the Sent Items folder first so the reply is not sent twice. To stop everything, deactivate the workflow.

## Test status

Tested on n8n 2.49.9 with simulated Microsoft Graph and Anthropic APIs: import, activation, all five categories, duplicate check, notification, label and move (including a failed move), digest, reply approved, reply declined, approval timeout, AI failure and error email.

After the sticky notes and the start form were added, these were tested again in the same setup: import, activation, triage, notification, label, duplicate check, start form, reply approved and error email.

Not yet tested with a real mailbox or a real AI model.
