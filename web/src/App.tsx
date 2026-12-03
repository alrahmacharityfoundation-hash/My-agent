import { FormEvent, useEffect, useState } from "react";

const API = "/api";

type Script = {
  id: number;
  topic: string;
  title: string | null;
  caption: string | null;
  body: string;
  status: "draft" | "pending" | "approved" | "rejected";
};

export default function App() {
  const [topic, setTopic] = useState("");
  const [body, setBody] = useState("");
  const [scripts, setScripts] = useState<Script[]>([]);
  const [message, setMessage] = useState("");

  async function loadScripts() {
    const response = await fetch(`${API}/scripts`);
    if (response.ok) setScripts(await response.json());
  }

  useEffect(() => {
    loadScripts();
  }, []);

  async function saveDraft(event: FormEvent) {
    event.preventEvent?.();
    event.preventDefault();
    setMessage("");

    const response = await fetch(`${API}/scripts`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ topic, body, title: topic, caption: "" })
    });

    if (!response.ok) {
      setMessage("Could not save the draft.");
      return;
    }

    setTopic("");
    setBody("");
    setMessage("Draft saved.");
    await loadScripts();
  }

  async function approve(id: number) {
    await fetch(`${API}/scripts/${id}/status`, {
      method: "PATCH",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ status: "approved" })
    });
    await loadScripts();
  }

  return (
    <main className="app">
      <header>
        <div>
          <p className="eyebrow">MY-AGENT</p>
          <h1>Content workspace</h1>
        </div>
        <span className="status">Local</span>
      </header>

      <section className="card">
        <h2>New original draft</h2>
        <form onSubmit={saveDraft}>
          <label>
            Topic
            <input value={topic} onChange={(event) => setTopic(event.target.value)} placeholder="What should this post be about?" required />
          </label>
          <label>
            Script
            <textarea value={body} onChange={(event) => setBody(event.target.value)} placeholder="Write or paste your original script..." required />
          </label>
          <button type="submit">Save draft</button>
        </form>
        {message && <p className="message">{message}</p>}
      </section>

      <section>
        <h2>Drafts</h2>
        {scripts.length === 0 && <p className="empty">No drafts yet.</p>}
        {scripts.map((script) => (
          <article className="draft" key={script.id}>
            <div className="draft-head">
              <h3>{script.topic}</h3>
              <span className={`badge ${script.status}`}>{script.status}</span>
            </div>
            <p>{script.body}</p>
            {script.status !== "approved" && (
              <button className="secondary" onClick={() => approve(script.id)}>Approve</button>
            )}
          </article>
        ))}
      </section>
    </main>
  );
}
