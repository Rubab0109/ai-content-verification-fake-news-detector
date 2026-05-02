import React, { useMemo, useState } from "react";
import { AlertCircle, History, Loader2, Newspaper, SearchCheck, ShieldCheck, Trash2 } from "lucide-react";
import { analyzeContent } from "./lib/api.js";
import { clearHistory, getHistory, saveHistoryItem } from "./lib/history.js";
import ResultDashboard from "./components/ResultDashboard.jsx";

const sampleClaim =
  "URGENT! Government has announced free scholarships and laptops for every student. Share this message now before midnight or your name will not be included.";

function Header({ page, setPage }) {
  return (
    <header className="sticky top-0 z-20 border-b border-white/10 bg-slate-950/75 backdrop-blur">
      <div className="mx-auto flex max-w-7xl items-center justify-between px-4 py-4">
        <button onClick={() => setPage("home")} className="flex items-center gap-3">
          <div className="rounded-2xl bg-cyan-400/15 p-2 text-cyan-300">
            <ShieldCheck className="h-6 w-6" />
          </div>
          <div className="text-left">
            <p className="text-sm text-slate-400">AI Content Verification</p>
            <h1 className="text-base font-black text-white sm:text-xl">Fake News Detector</h1>
          </div>
        </button>

        <nav className="flex gap-2">
          <button
            onClick={() => setPage("home")}
            className={`rounded-2xl px-4 py-2 text-sm font-semibold transition ${page === "home" ? "bg-cyan-400 text-slate-950" : "bg-white/5 text-slate-200 hover:bg-white/10"}`}
          >
            Analyze
          </button>
          <button
            onClick={() => setPage("history")}
            className={`rounded-2xl px-4 py-2 text-sm font-semibold transition ${page === "history" ? "bg-cyan-400 text-slate-950" : "bg-white/5 text-slate-200 hover:bg-white/10"}`}
          >
            History
          </button>
        </nav>
      </div>
    </header>
  );
}

function AnalyzerPage() {
  const [claim, setClaim] = useState("");
  const [contentType, setContentType] = useState("General Content");
  const [region, setRegion] = useState("Pakistan");
  const [result, setResult] = useState(null);
  const [error, setError] = useState("");
  const [loading, setLoading] = useState(false);

  const wordCount = useMemo(() => claim.trim().split(/\s+/).filter(Boolean).length, [claim]);

  async function handleAnalyze() {
    setError("");
    setResult(null);

    if (!claim.trim()) {
      setError("Please paste a claim, post, caption, or article text first.");
      return;
    }

    setLoading(true);
    try {
      const data = await analyzeContent({ claim, contentType, region });
      setResult(data);
      saveHistoryItem({ ...data, original_claim: claim });
    } catch (err) {
      setError(err.message || "Something went wrong while analyzing.");
    } finally {
      setLoading(false);
    }
  }

  return (
    <main className="mx-auto max-w-7xl px-4 py-8">
      <section className="grid gap-8 lg:grid-cols-[1.05fr_0.95fr] lg:items-start">
        <div className="space-y-6">
          <div className="rounded-3xl border border-white/10 bg-white/[0.04] p-6 shadow-glow backdrop-blur">
            <div className="mb-5 inline-flex rounded-full border border-cyan-300/20 bg-cyan-300/10 px-4 py-2 text-sm text-cyan-100">
              Pakistan-focused • General content verifier • No database
            </div>
            <h2 className="text-4xl font-black tracking-tight text-white md:text-5xl">
              Verify before you share.
            </h2>
            <p className="mt-4 max-w-2xl text-base leading-8 text-slate-300">
              Paste any news claim, WhatsApp forward, social media post, article text, caption, or screenshot text.
              The app checks suspicious patterns and uses AI to generate an advisory authenticity report.
            </p>
          </div>

          <div className="rounded-3xl border border-white/10 bg-slate-900/80 p-5 shadow-glow">
            <label className="mb-2 block text-sm font-bold text-slate-100">Paste content to verify</label>
            <textarea
              value={claim}
              onChange={(event) => setClaim(event.target.value)}
              placeholder="Example: URGENT! Share this message now..."
              className="min-h-56 w-full resize-y rounded-3xl border border-white/10 bg-slate-950 p-4 text-slate-100 outline-none ring-cyan-400/40 placeholder:text-slate-500 focus:ring-4"
            />
            <div className="mt-3 flex flex-col gap-3 sm:flex-row sm:items-center sm:justify-between">
              <p className="text-sm text-slate-400">{wordCount} words</p>
              <button
                type="button"
                onClick={() => setClaim(sampleClaim)}
                className="rounded-2xl border border-white/10 bg-white/5 px-4 py-2 text-sm font-semibold text-slate-200 hover:bg-white/10"
              >
                Use sample viral claim
              </button>
            </div>

            <div className="mt-5 grid gap-4 sm:grid-cols-2">
              <div>
                <label className="mb-2 block text-sm font-bold text-slate-100">Content type</label>
                <select
                  value={contentType}
                  onChange={(event) => setContentType(event.target.value)}
                  className="w-full rounded-2xl border border-white/10 bg-slate-950 p-3 text-slate-100 outline-none focus:ring-4 focus:ring-cyan-400/30"
                >
                  <option>General Content</option>
                  <option>WhatsApp Forward</option>
                  <option>Social Media Post</option>
                  <option>Article</option>
                  <option>Political Claim</option>
                  <option>Health Claim</option>
                  <option>Screenshot Text</option>
                </select>
              </div>
              <div>
                <label className="mb-2 block text-sm font-bold text-slate-100">Local context</label>
                <select
                  value={region}
                  onChange={(event) => setRegion(event.target.value)}
                  className="w-full rounded-2xl border border-white/10 bg-slate-950 p-3 text-slate-100 outline-none focus:ring-4 focus:ring-cyan-400/30"
                >
                  <option>Pakistan</option>
                  <option>Global</option>
                  <option>University / Student Context</option>
                  <option>Health / Public Safety</option>
                </select>
              </div>
            </div>

            {error && (
              <div className="mt-4 flex items-start gap-2 rounded-2xl border border-red-400/20 bg-red-400/10 p-4 text-sm text-red-100">
                <AlertCircle className="mt-0.5 h-5 w-5 shrink-0" />
                {error}
              </div>
            )}

            <button
              onClick={handleAnalyze}
              disabled={loading}
              className="mt-5 flex w-full items-center justify-center gap-2 rounded-3xl bg-cyan-400 px-5 py-4 text-base font-black text-slate-950 shadow-glow transition hover:bg-cyan-300 disabled:cursor-not-allowed disabled:opacity-70"
            >
              {loading ? <Loader2 className="h-5 w-5 animate-spin" /> : <SearchCheck className="h-5 w-5" />}
              {loading ? "Analyzing..." : "Analyze Content"}
            </button>
          </div>
        </div>

        <aside className="space-y-5">
          <div className="rounded-3xl border border-white/10 bg-gradient-to-br from-cyan-400/10 to-blue-500/10 p-6 shadow-glow">
            <Newspaper className="mb-4 h-10 w-10 text-cyan-300" />
            <h3 className="text-2xl font-black text-white">What this app detects</h3>
            <div className="mt-4 grid gap-3 text-sm text-slate-200">
              {[
                "Missing source or original link",
                "Emotional manipulation and urgency",
                "Share/forward pressure",
                "Political, health, finance, disaster, or safety sensitivity",
                "Exaggeration, vague claims, and misleading wording",
                "Safer rewrite for responsible sharing"
              ].map((item) => (
                <div key={item} className="rounded-2xl border border-white/10 bg-slate-950/50 p-3">
                  {item}
                </div>
              ))}
            </div>
          </div>

          <div className="rounded-3xl border border-yellow-300/20 bg-yellow-300/10 p-5 text-sm leading-7 text-yellow-50">
            <strong>Important:</strong> AI cannot guarantee real-world truth. This system is an awareness and verification assistant.
            Always check official sources before sharing sensitive content.
          </div>
        </aside>
      </section>

      <ResultDashboard result={result} />
    </main>
  );
}

function HistoryPage() {
  const [items, setItems] = useState(getHistory());

  function handleClear() {
    clearHistory();
    setItems([]);
  }

  return (
    <main className="mx-auto max-w-7xl px-4 py-8">
      <div className="mb-6 flex flex-col gap-3 sm:flex-row sm:items-center sm:justify-between">
        <div>
          <div className="mb-2 inline-flex items-center gap-2 rounded-full border border-cyan-300/20 bg-cyan-300/10 px-4 py-2 text-sm text-cyan-100">
            <History className="h-4 w-4" />
            Browser-only history
          </div>
          <h2 className="text-3xl font-black text-white">Previous Checks</h2>
          <p className="mt-2 text-slate-400">Saved in this browser using localStorage. No server database is used.</p>
        </div>
        <button
          onClick={handleClear}
          className="inline-flex items-center justify-center gap-2 rounded-2xl border border-red-400/30 bg-red-400/10 px-4 py-3 text-sm font-bold text-red-100 hover:bg-red-400/20"
        >
          <Trash2 className="h-4 w-4" />
          Clear History
        </button>
      </div>

      {items.length === 0 ? (
        <div className="rounded-3xl border border-white/10 bg-white/[0.04] p-8 text-center text-slate-300">
          No history yet. Analyze content first.
        </div>
      ) : (
        <div className="grid gap-4">
          {items.map((item) => (
            <article key={item.id} className="rounded-3xl border border-white/10 bg-white/[0.04] p-5 shadow-glow">
              <div className="flex flex-col gap-3 md:flex-row md:items-start md:justify-between">
                <div>
                  <p className="text-xs uppercase tracking-widest text-slate-500">
                    {new Date(item.analyzed_at * 1000).toLocaleString()} • {item.content_type}
                  </p>
                  <h3 className="mt-2 text-xl font-black text-white">{item.label}</h3>
                  <p className="mt-2 line-clamp-3 text-sm leading-6 text-slate-300">{item.input_summary}</p>
                </div>
                <div className="rounded-2xl border border-cyan-300/20 bg-cyan-300/10 px-5 py-3 text-center">
                  <div className="text-3xl font-black text-cyan-200">{item.authenticity_score}</div>
                  <div className="text-xs uppercase tracking-widest text-cyan-100">score</div>
                </div>
              </div>
            </article>
          ))}
        </div>
      )}
    </main>
  );
}

export default function App() {
  const [page, setPage] = useState("home");

  return (
    <div className="min-h-screen bg-[radial-gradient(circle_at_top_left,rgba(34,211,238,0.16),transparent_35%),radial-gradient(circle_at_top_right,rgba(59,130,246,0.16),transparent_35%),#020617] text-white">
      <Header page={page} setPage={setPage} />
      {page === "home" ? <AnalyzerPage /> : <HistoryPage />}
      <footer className="mx-auto max-w-7xl px-4 py-8 text-center text-sm text-slate-500">
        AI Content Verification & Fake News Detector • Advisory only • Verify from trusted sources
      </footer>
    </div>
  );
}
