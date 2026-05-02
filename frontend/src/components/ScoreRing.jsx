import React from "react";

export default function ScoreRing({ score = 0 }) {
  const safeScore = Math.max(0, Math.min(100, Number(score) || 0));
  const strokeDasharray = 2 * Math.PI * 42;
  const strokeDashoffset = strokeDasharray - (safeScore / 100) * strokeDasharray;

  return (
    <div className="relative h-36 w-36">
      <svg className="h-full w-full -rotate-90" viewBox="0 0 100 100" aria-label={`Authenticity score ${safeScore}`}>
        <circle cx="50" cy="50" r="42" stroke="currentColor" strokeWidth="9" fill="transparent" className="text-slate-800" />
        <circle
          cx="50"
          cy="50"
          r="42"
          stroke="currentColor"
          strokeWidth="9"
          fill="transparent"
          strokeDasharray={strokeDasharray}
          strokeDashoffset={strokeDashoffset}
          strokeLinecap="round"
          className="text-cyan-400 drop-shadow"
        />
      </svg>
      <div className="absolute inset-0 flex flex-col items-center justify-center">
        <span className="text-4xl font-black text-white">{safeScore}</span>
        <span className="text-xs uppercase tracking-widest text-slate-400">/100</span>
      </div>
    </div>
  );
}
