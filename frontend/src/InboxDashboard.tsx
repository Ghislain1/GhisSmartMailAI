import { useCallback, useEffect, useState } from "react";
import { fetchMails, syncMails, type Mail, type SortBy, type SortDir } from "./api";

const PAGE_SIZE = 10;

function formatTime(iso: string): string {
  const d = new Date(iso);
  if (Number.isNaN(d.getTime())) return iso;
  return d.toLocaleString(undefined, {
    month: "short",
    day: "numeric",
    hour: "2-digit",
    minute: "2-digit",
  });
}

function senderName(sender: string): string {
  const idx = sender.indexOf("<");
  return (idx > 0 ? sender.slice(0, idx) : sender).trim();
}

const CATEGORY_LABEL: Record<string, string> = {
  "action-required": "Action required",
  info: "Info",
  newsletter: "Newsletter",
  spam: "Spam",
  meeting: "Meeting",
};

const PRIORITY_LABEL: Record<string, string> = { high: "High", medium: "Medium", low: "Low" };

type Props = { userEmail: string };

export default function InboxDashboard({ userEmail }: Props) {
  const [mails, setMails] = useState<Mail[]>([]);
  const [total, setTotal] = useState(0);
  const [page, setPage] = useState(1);
  const [sortBy, setSortBy] = useState<SortBy>("received_at");
  const [sortDir, setSortDir] = useState<SortDir>("desc");
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);
  const [syncing, setSyncing] = useState(false);
  const [lastSynced, setLastSynced] = useState<string | null>(null);

  const load = useCallback(async () => {
    setLoading(true);
    setError(null);
    try {
      const data = await fetchMails({ page, pageSize: PAGE_SIZE, sortBy, sortDir });
      setMails(data.items);
      setTotal(data.total);
    } catch (e) {
      setError(e instanceof Error ? e.message : "Failed to load mails");
    } finally {
      setLoading(false);
    }
  }, [page, sortBy, sortDir]);

  useEffect(() => {
    void load();
  }, [load]);

  const onSync = async () => {
    setSyncing(true);
    setError(null);
    try {
      const res = await syncMails();
      setLastSynced(res.synced_at);
      setPage(1);
      // reload; if already on page 1/same deps, force via direct fetch
      const data = await fetchMails({ page: 1, pageSize: PAGE_SIZE, sortBy, sortDir });
      setMails(data.items);
      setTotal(data.total);
    } catch (e) {
      setError(e instanceof Error ? e.message : "Sync failed");
    } finally {
      setSyncing(false);
      setLoading(false);
    }
  };

  const toggleSort = (col: SortBy) => {
    if (sortBy === col) {
      setSortDir((d) => (d === "asc" ? "desc" : "asc"));
    } else {
      setSortBy(col);
      setSortDir(col === "received_at" ? "desc" : "asc");
    }
    setPage(1);
  };

  const totalPages = Math.max(1, Math.ceil(total / PAGE_SIZE));
  const from = total === 0 ? 0 : (page - 1) * PAGE_SIZE + 1;
  const to = Math.min(page * PAGE_SIZE, total);

  const sortMark = (col: SortBy) => (sortBy === col ? (sortDir === "asc" ? " ▲" : " ▼") : "");

  return (
    <section className="card inbox">
      <div className="inbox-head">
        <div>
          <h2>Inbox</h2>
          <p className="muted small">
            {total} message{total === 1 ? "" : "s"}
            {lastSynced ? ` · Synced ${formatTime(lastSynced)}` : ""}
          </p>
        </div>
        <div className="inbox-actions">
          <button className="btn" type="button" onClick={() => void load()} disabled={loading || syncing}>
            Refresh
          </button>
          <button className="btn primary" type="button" onClick={() => void onSync()} disabled={syncing}>
            {syncing ? "Syncing..." : "Sync mail"}
          </button>
        </div>
      </div>

      {error ? (
        <div className="error-box" role="alert">
          <p className="error">{error}</p>
          <button className="btn" type="button" onClick={() => void load()}>Retry</button>
        </div>
      ) : null}

      {loading ? (
        <div className="loading" aria-live="polite">Loading mails...</div>
      ) : mails.length === 0 ? (
        <div className="empty">
          <p className="empty-title">No mail synced yet</p>
          <p className="muted">Click &quot;Sync mail&quot; to pull messages from Outlook for {userEmail}.</p>
        </div>
      ) : (
        <>
          <div className="table-wrap">
            <table className="mail-table">
              <thead>
                <tr>
                  <th className="sortable" onClick={() => toggleSort("sender")}>Sender{sortMark("sender")}</th>
                  <th className="sortable" onClick={() => toggleSort("subject")}>Subject{sortMark("subject")}</th>
                  <th>Preview</th>
                  <th className="sortable" onClick={() => toggleSort("category")}>Category{sortMark("category")}</th>
                  <th className="sortable" onClick={() => toggleSort("priority")}>Priority{sortMark("priority")}</th>
                  <th className="sortable col-time" onClick={() => toggleSort("received_at")}>Time{sortMark("received_at")}</th>
                </tr>
              </thead>
              <tbody>
                {mails.map((m) => (
                  <tr key={m.id} className={m.unread ? "unread" : ""}>
                    <td className="col-sender" title={m.sender}>{senderName(m.sender)}</td>
                    <td className="col-subject">
                      {m.unread ? <span className="dot" aria-label="Unread" /> : null}
                      {m.subject}
                    </td>
                    <td className="col-preview" title={m.preview}>{m.preview}</td>
                    <td><span className={`pill cat cat-${m.category}`}>{CATEGORY_LABEL[m.category] ?? m.category}</span></td>
                    <td><span className={`pill prio prio-${m.priority}`}>{PRIORITY_LABEL[m.priority] ?? m.priority}</span></td>
                    <td className="col-time">{formatTime(m.received_at)}</td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
          <div className="pager">
            <span className="muted small">Showing {from}-{to} of {total}</span>
            <div className="pager-controls">
              <button className="btn" type="button" onClick={() => setPage((p) => Math.max(1, p - 1))} disabled={page <= 1}>
                Previous
              </button>
              <span className="page-indicator">Page {page} of {totalPages}</span>
              <button className="btn" type="button" onClick={() => setPage((p) => Math.min(totalPages, p + 1))} disabled={page >= totalPages}>
                Next
              </button>
            </div>
          </div>
        </>
      )}
    </section>
  );
}
