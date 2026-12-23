import { FormEvent, useState } from "react";
import { getSession, signIn, signOut, type Session } from "./auth";

export default function App() {
  const [session, setSession] = useState<Session | null>(() => getSession());
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [error, setError] = useState<string | null>(null);

  const onSubmit = (e: FormEvent) => {
    e.preventDefault();
    const trimmed = email.trim();
    if (!trimmed || !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(trimmed)) {
      setError("Enter a valid email address.");
      return;
    }
    if (password.trim().length < 4) {
      setError("Password must be at least 4 characters.");
      return;
    }
    setError(null);
    setSession(signIn(trimmed));
    setPassword("");
  };

  const onLogout = () => {
    signOut();
    setSession(null);
    setEmail("");
    setPassword("");
    setError(null);
  };

  if (!session) {
    return (
      <main className="page">
        <section className="card">
          <p className="eyebrow">GhisSmartMailAI</p>
          <h1>Sign in</h1>
          <p className="muted">Access your smart mail dashboard.</p>
          <form className="form" onSubmit={onSubmit}>
            <label className="label" htmlFor="email">
              Email
            </label>
            <input
              id="email"
              className="input"
              type="email"
              autoComplete="username"
              value={email}
              onChange={(e) => setEmail(e.target.value)}
              placeholder="you@example.com"
              required
            />
            <label className="label" htmlFor="password">
              Password
            </label>
            <input
              id="password"
              className="input"
              type="password"
              autoComplete="current-password"
              value={password}
              onChange={(e) => setPassword(e.target.value)}
              placeholder="Enter your password"
              required
            />
            {error ? <p className="error" role="alert">{error}</p> : null}
            <button className="btn primary" type="submit">
              Sign in
            </button>
          </form>
          <p className="hint">Demo sign-in: session is stored locally for this browser tab.</p>
        </section>
      </main>
    );
  }

  return (
    <main className="page">
      <header className="topbar">
        <div>
          <p className="eyebrow">GhisSmartMailAI</p>
          <h1 className="title">Inbox</h1>
          <p className="muted">Signed in as {session.email}</p>
        </div>
        <button className="btn" type="button" onClick={onLogout}>
          Log out
        </button>
      </header>
      <section className="card inbox">
        <div className="inbox-head">
          <h2>Inbox dashboard</h2>
          <span className="badge">0 messages</span>
        </div>
        <p className="muted">
          Your mailbox is connected. Synced emails and AI insights will appear here.
        </p>
        <div className="empty">
          <p className="empty-title">No mail synced yet</p>
          <p className="muted">Use sync (coming next) to pull messages from Outlook.</p>
        </div>
      </section>
    </main>
  );
}
