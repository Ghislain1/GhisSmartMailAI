export type Session = {
  email: string;
  signedInAt: string;
};

const KEY = "ghismartmailai.session";

export function getSession(): Session | null {
  try {
    const raw = sessionStorage.getItem(KEY);
    if (!raw) return null;
    const parsed = JSON.parse(raw) as Partial<Session>;
    if (typeof parsed.email !== "string" || !parsed.email) return null;
    if (typeof parsed.signedInAt !== "string") return null;
    return { email: parsed.email, signedInAt: parsed.signedInAt };
  } catch {
    return null;
  }
}

export function signIn(email: string): Session {
  const session: Session = { email, signedInAt: new Date().toISOString() };
  sessionStorage.setItem(KEY, JSON.stringify(session));
  return session;
}

export function signOut(): void {
  sessionStorage.removeItem(KEY);
}
