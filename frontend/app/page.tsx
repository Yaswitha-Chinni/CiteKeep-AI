"use client";

import { useEffect, useState } from "react";

type Business = {
  id: string; name: string; address?: string | null; phone?: string | null;
  category?: string | null; website?: string | null;
};

const API = process.env.NEXT_PUBLIC_API_URL || "http://localhost:8000";

export default function Home() {
  const [businesses, setBusinesses] = useState<Business[]>([]);
  const [name, setName] = useState("");
  const [category, setCategory] = useState("");
  const [error, setError] = useState("");

  async function load() {
    try {
      const res = await fetch(`${API}/api/businesses`);
      if (!res.ok) throw new Error("API request failed");
      setBusinesses(await res.json());
      setError("");
    } catch {
      setError("Cannot reach the API. Start the FastAPI backend on port 8000.");
    }
  }

  useEffect(() => { load(); }, []);

  async function addBusiness(e: React.FormEvent) {
    e.preventDefault();
    const res = await fetch(`${API}/api/businesses`, {
      method: "POST", headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ name, category }),
    });
    if (!res.ok) { setError("Could not create business."); return; }
    setName(""); setCategory(""); await load();
  }

  return (
    <div className="shell">
      <aside className="sidebar">
        <div className="brand">✦ CiteKeep AI</div>
        <div className="tagline">Your business data. Your history.</div>
        <nav className="nav">
          <span className="active">Overview</span><span>Business Directory</span>
          <span>Add Business</span><span>Citation Audit</span><span>Duplicate Detection</span>
          <span>SEO Intelligence</span><span>AI Memory Center</span><span>Activity History</span>
        </nav>
      </aside>
      <main className="main">
        <div className="topline">
          <div><div className="eyebrow">WORKSPACE / OVERVIEW</div><h1>Business intelligence</h1>
          <div className="muted">Keep business information consistent and learn from every approved correction.</div></div>
          <span className="pill">Human approval enabled</span>
        </div>

        <div className="grid">
          <div className="card"><div className="muted">Businesses tracked</div><div className="metric">{businesses.length}</div><div className="muted">In this workspace</div></div>
          <div className="card"><div className="muted">Pending recommendations</div><div className="metric">—</div><div className="muted">Connect audit workflow</div></div>
          <div className="card"><div className="muted">Memory status</div><div className="metric" style={{fontSize:22}}>Not configured</div><div className="muted">Connect Hindsight to enable learning</div></div>
        </div>

        <div className="section grid" style={{gridTemplateColumns:"minmax(0,1fr) minmax(280px,0.8fr)"}}>
          <section className="card">
            <h2>Business directory</h2>
            {error && <p style={{color:"#b42318"}}>{error}</p>}
            {businesses.length === 0 ? <p className="muted">No businesses yet. Add a demo business to begin.</p> :
              businesses.map(b => <div className="row" key={b.id}><div><strong>{b.name}</strong><div className="muted">{b.category || "Uncategorized"} · {b.phone || "No phone"}</div></div><span className="pill">Tracked</span></div>)}
          </section>
          <section className="card">
            <h2>Add a business</h2>
            <form onSubmit={addBusiness}>
              <label>Business name</label><input value={name} onChange={e=>setName(e.target.value)} required placeholder="e.g. Warangal Brew House"/>
              <label>Category</label><input value={category} onChange={e=>setCategory(e.target.value)} placeholder="e.g. Cafe"/>
              <button className="primary" type="submit">Add business</button>
            </form>
          </section>
        </div>

        <section className="card section">
          <h2>How CiteKeep learns</h2>
          <div className="row"><span>01 · Extract business information</span><span className="pill">Input</span></div>
          <div className="row"><span>02 · Compare with verified records and recalled context</span><span className="pill">Reason</span></div>
          <div className="row"><span>03 · Ask the owner to approve or reject changes</span><span className="pill">Human review</span></div>
          <div className="row"><span>04 · Retain approved corrections for future audits</span><span className="pill">Learn</span></div>
        </section>
      </main>
    </div>
  );
}
