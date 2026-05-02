import React from "react";
import { AlertTriangle, CheckCircle2, ClipboardCheck, Info, Lightbulb, ShieldAlert, Sparkles } from "lucide-react";
import ScoreRing from "./ScoreRing.jsx";

function labelClasses(label) {
  if (label === "Likely True") return "border-emerald-400/30 bg-emerald-400/10 text-emerald-200";
  if (label === "Uncertain") return "border-yellow-400/30 bg-yellow-400/10 text-yellow-200";
  if (label === "Misleading") return "border-orange-400/30 bg-orange-400/10 text-orange-200";
  return "border-red-400/30 bg-red-400/10 text-red-200";
}

function Card({ title, icon: Icon, children }) {
  return (
    <section className="rounded-3xl border border-white/10 bg-white/[0.04] p-5 shadow-glow backdrop-blur">
      <div className="mb-3 flex items-center gap-2">
        <Icon className="h-5 w-5 text-cyan-300" />
        <h3 className="text-lg font-bold text-white">{title}</h3>
      </div>
      {children}
    </section>
  );
}

function List({ items = [] }) {
  return (
    <ul className="space-y-2 text-sm text-slate-200">
      {items.map((item, index) => (
        <li key={`${item}-${index}`} className="rounded-2xl border border-white/10 bg-slate-950/60 p-3 leading-6">
          {item}
        </li>
      ))}
    </ul>
  );
}

export default function ResultDashboard({ result }) {
  if (!result) return null;

  return (
    <div className="mt-8 space-y-5">
      <div className="rounded-3xl border border-cyan-300/20 bg-gradient-to-br from-slate-900 to-slate-950 p-6 shadow-glow">
        <div className="flex flex-col gap-6 lg:flex-row lg:items-center lg:justify-between">
          <div className="space-y-4">
            <div className="inline-flex rounded-full border border-cyan-300/20 bg-cyan-300/10 px-4 py-2 text-sm text-cyan-100">
              Advisory AI Result • Verify before sharing
            </div>
            <h2 className="max-w-3xl text-3xl font-black text-white">Analysis Result</h2>
            <p className="max-w-3xl text-slate-300">{result.app_notice}</p>
            <div className={`inline-flex rounded-full border px-4 py-2 text-sm font-bold ${labelClasses(result.label)}`}>
              {result.label} • Confidence: {result.confidence}
            </div>
            {result.warnings?.length > 0 && (
              <div className="rounded-2xl border border-yellow-400/20 bg-yellow-400/10 p-3 text-sm text-yellow-100">
                {result.warnings.join(" ")}
              </div>
            )}
          </div>
          <ScoreRing score={result.authenticity_score} />
        </div>
      </div>

      <div className="grid gap-5 lg:grid-cols-2">
        <Card title="Red Flags" icon={ShieldAlert}>
          <List items={result.red_flags} />
        </Card>

        <Card title="AI Reasoning" icon={Info}>
          <p className="rounded-2xl border border-white/10 bg-slate-950/60 p-4 text-sm leading-7 text-slate-200">
            {result.reasoning}
          </p>
        </Card>

        <Card title="Verification Checklist" icon={ClipboardCheck}>
          <List items={result.verification_checklist} />
        </Card>

        <Card title="Suggested Verification Sources" icon={CheckCircle2}>
          <List items={result.suggested_sources} />
        </Card>

        <Card title="Safe Sharing Recommendation" icon={Sparkles}>
          <p className="rounded-2xl border border-cyan-300/15 bg-cyan-300/10 p-4 text-sm leading-7 text-cyan-50">
            {result.safe_rewrite}
          </p>
        </Card>

        <Card title="User Awareness Tips" icon={Lightbulb}>
          <List items={result.awareness_tips} />
        </Card>
      </div>

      <details className="rounded-3xl border border-white/10 bg-white/[0.03] p-5 text-slate-300">
        <summary className="cursor-pointer text-sm font-bold text-slate-100">
          Technical suspicious-pattern details
        </summary>
        <pre className="mt-4 overflow-x-auto rounded-2xl bg-slate-950 p-4 text-xs text-slate-300">
          {JSON.stringify(result.suspicious_patterns, null, 2)}
        </pre>
      </details>

      <div className="rounded-3xl border border-orange-300/20 bg-orange-300/10 p-5 text-sm leading-7 text-orange-50">
        <div className="mb-1 flex items-center gap-2 font-bold">
          <AlertTriangle className="h-5 w-5" />
          Important limitation
        </div>
        This app does not prove truth or falsehood. It detects risk patterns and uses an LLM for advisory analysis. Always verify sensitive content from trusted sources.
      </div>
    </div>
  );
}
