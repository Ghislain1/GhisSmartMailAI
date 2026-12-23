export type MailCategory = "action-required" | "info" | "newsletter" | "spam" | "meeting";
export type MailPriority = "high" | "medium" | "low";

export type Mail = {
  id: string;
  sender: string;
  subject: string;
  preview: string;
  received_at: string;
  category: MailCategory;
  priority: MailPriority;
  unread: boolean;
};

export type MailListResponse = {
  items: Mail[];
  total: number;
  page: number;
  page_size: number;
};

export type SortBy = "received_at" | "sender" | "subject" | "priority" | "category";
export type SortDir = "asc" | "desc";

const BASE = (import.meta.env.VITE_API_BASE_URL as string | undefined)?.replace(/\/$/, "") || "";

export async function fetchMails(params: {
  page: number;
  pageSize: number;
  sortBy: SortBy;
  sortDir: SortDir;
}): Promise<MailListResponse> {
  const q = new URLSearchParams({
    page: String(params.page),
    page_size: String(params.pageSize),
    sort_by: params.sortBy,
    sort_dir: params.sortDir,
  });
  const res = await fetch(`${BASE}/api/mails?${q.toString()}`);
  if (!res.ok) throw new Error(`Failed to load mails (${res.status})`);
  return (await res.json()) as MailListResponse;
}

export async function syncMails(): Promise<{ status: string; added: number; total: number; synced_at: string }> {
  const res = await fetch(`${BASE}/api/mails/sync`, { method: "POST" });
  if (!res.ok) throw new Error(`Sync failed (${res.status})`);
  return res.json();
}
