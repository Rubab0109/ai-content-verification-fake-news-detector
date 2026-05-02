"""
AI Content Verification & Fake News Detector - Backend API
FastAPI + LLM provider integration.

This backend is intentionally stateless:
- No SQL database
- No user accounts
- No private content is stored on the server
- Frontend history is saved only in the user's browser localStorage

Run locally:
    uvicorn app:app --reload

Deploy on Vercel:
    vercel --prod
"""

from __future__ import annotations

import json
import os
import re
import time
from typing import Any, Dict, List, Optional

import httpx
from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field, field_validator


APP_NAME = "AI Content Verification & Fake News Detector"
APP_VERSION = "1.0.0"


load_dotenv()


# -----------------------------
# Pydantic request/response models
# -----------------------------

class AnalyzeRequest(BaseModel):
    claim: str = Field(..., min_length=1, description="News claim, social media post, article, caption, or forwarded message.")
    content_type: str = Field(default="General Content", description="General Content, WhatsApp Forward, Social Media Post, Article, Political Claim, Health Claim, Screenshot Text")
    region: str = Field(default="Pakistan", description="Default local context is Pakistan.")

    @field_validator("claim")
    @classmethod
    def clean_claim(cls, value: str) -> str:
        value = value.strip()
        if not value:
            raise ValueError("Claim text is empty.")
        return value


class AnalyzeResponse(BaseModel):
    id: str
    analyzed_at: int
    app_notice: str
    input_summary: str
    content_type: str
    authenticity_score: int
    label: str
    confidence: str
    reasoning: str
    red_flags: List[str]
    verification_checklist: List[str]
    suggested_sources: List[str]
    safe_rewrite: str
    awareness_tips: List[str]
    suspicious_patterns: Dict[str, Any]
    llm_provider: str
    is_demo_result: bool
    warnings: List[str]


# -----------------------------
# FastAPI app + CORS
# -----------------------------

app = FastAPI(
    title=APP_NAME,
    version=APP_VERSION,
    description="Advisory AI system for checking suspicious content and fake-news patterns. It does not guarantee truth.",
)

cors_origins = os.getenv("CORS_ORIGINS", "*")
allowed_origins = ["*"] if cors_origins.strip() == "*" else [origin.strip() for origin in cors_origins.split(",") if origin.strip()]

app.add_middleware(
    CORSMiddleware,
    allow_origins=allowed_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# -----------------------------
# Prompt engineering
# -----------------------------

ANALYSIS_SCHEMA_DESCRIPTION = """
Return ONLY valid JSON with this exact structure:
{
  "authenticity_score": 0-100 integer where 0 means very likely fake and 100 means more likely reliable,
  "label": one of ["Likely True", "Uncertain", "Misleading", "Likely Fake"],
  "confidence": one of ["Low", "Medium", "High"],
  "reasoning": "brief explanation in simple English",
  "red_flags": ["list of suspicious signs"],
  "verification_checklist": ["clear verification steps"],
  "suggested_sources": ["reliable source categories or names"],
  "safe_rewrite": "neutral safer version that avoids unverified claims",
  "awareness_tips": ["tips for safe sharing"]
}
"""


def build_analysis_prompt(claim: str, content_type: str, region: str) -> List[Dict[str, str]]:
    system_prompt = f"""
You are a careful AI misinformation analysis assistant for students and social media users in {region}.
Your job is NOT to claim absolute truth. Your output is advisory only.
Analyze any kind of content: news claim, WhatsApp forward, tweet/post, caption, article, political/social claim,
health claim, screenshot text, viral rumor, or emotional message.

Judge the content using these criteria:
1. Source quality and whether an official/reliable source is mentioned.
2. Emotional manipulation, fear, hate, urgency, or pressure to share.
3. Missing date, place, author, evidence, original link, or context.
4. Exaggerated wording, conspiracy framing, or one-sided claims.
5. Misinformation patterns common in viral social media messages.
6. For Pakistan context, suggest verification from official portals, credible media, and fact-checking sources.
7. Generate a safe rewrite that says the content is unverified and should be checked before sharing.

Important:
- Never say "100% true" or "100% fake".
- Do not create fake citations.
- Do not invent live news search results.
- If evidence is insufficient, label as Uncertain or Misleading.
- Be extra careful with political, religious, ethnic, health, finance, disaster, and security claims.
{ANALYSIS_SCHEMA_DESCRIPTION}
""".strip()

    user_prompt = f"""
Content type: {content_type}
Region/local context: {region}

Analyze this content:

\"\"\"{claim}\"\"\"
""".strip()

    return [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": user_prompt},
    ]


# -----------------------------
# Heuristic scoring module
# -----------------------------

EMOTIONAL_WORDS = [
    "breaking", "urgent", "shocking", "must share", "share now", "viral", "exposed", "hidden truth",
    "alert", "danger", "warning", "forward", "everyone must know", "confirmed news",
    "foran", "jaldi", "share karo", "zaroor share", "khufia", "sazish", "afwah", "tabahi",
    "حیران کن", "فوری", "ضرور شیئر", "خبردار"
]

SOURCE_WORDS = [
    "according to", "source:", "report by", "official", "gov.pk", "dawn.com", "reuters.com",
    "apnews.com", "bbc.com", "geo.tv", "arynews.tv", "samaa.tv", "tribune.com.pk",
    "who.int", "sbp.org.pk", "ecp.gov.pk", "pta.gov.pk"
]

POLITICAL_SOCIAL_WORDS = [
    "government", "minister", "prime minister", "election", "party", "army", "police", "court",
    "protest", "sect", "religion", "minority", "ethnic", "pti", "pmln", "ppp", "establishment",
    "hakoomat", "wazir", "siyasat", "intikhab", "fauj", "adalt"
]

HEALTH_FINANCE_SECURITY_WORDS = [
    "vaccine", "medicine", "cure", "doctor", "hospital", "virus", "disease", "bank", "prize",
    "loan", "investment", "free money", "atm", "cnic", "otp", "security alert", "blast", "attack",
    "earthquake", "flood", "waqar", "inaam", "rupay", "ilaaj", "dawai"
]


def has_url(text: str) -> bool:
    return bool(re.search(r"https?://|www\.", text, flags=re.IGNORECASE))


def find_phrases(text: str, phrases: List[str]) -> List[str]:
    lower = text.lower()
    return [phrase for phrase in phrases if phrase.lower() in lower]


def detect_suspicious_patterns(claim: str) -> Dict[str, Any]:
    words = re.findall(r"\b[\w'-]+\b", claim)
    upper_words = [w for w in words if len(w) > 3 and w.isupper()]
    exclamation_count = claim.count("!")
    question_count = claim.count("?")
    emotional_hits = find_phrases(claim, EMOTIONAL_WORDS)
    source_hits = find_phrases(claim, SOURCE_WORDS)
    political_hits = find_phrases(claim, POLITICAL_SOCIAL_WORDS)
    sensitive_hits = find_phrases(claim, HEALTH_FINANCE_SECURITY_WORDS)

    vague_source = bool(re.search(r"\b(sources say|some people say|heard that|kisi ne kaha|log keh rahe|reports claim)\b", claim, re.I))
    asks_to_share = bool(re.search(r"\b(share|forward|repost|spread|viral|شیئر|فاروڈ)\b", claim, re.I))
    missing_source = not has_url(claim) and not source_hits
    very_short = len(words) < 8

    risk_points = 0
    risk_points += min(len(emotional_hits) * 10, 25)
    risk_points += 15 if asks_to_share else 0
    risk_points += 15 if missing_source else 0
    risk_points += 10 if vague_source else 0
    risk_points += 10 if exclamation_count >= 2 else 0
    risk_points += 8 if len(upper_words) >= 2 else 0
    risk_points += 8 if very_short else 0
    risk_points += 8 if political_hits else 0
    risk_points += 8 if sensitive_hits else 0
    risk_points = min(risk_points, 85)

    return {
        "word_count": len(words),
        "has_url": has_url(claim),
        "missing_source": missing_source,
        "vague_source": vague_source,
        "asks_to_share": asks_to_share,
        "emotional_language": emotional_hits,
        "political_or_social_terms": political_hits[:8],
        "health_finance_security_terms": sensitive_hits[:8],
        "exclamation_count": exclamation_count,
        "question_count": question_count,
        "uppercase_emphasis_words": upper_words[:10],
        "heuristic_risk_points": risk_points,
        "very_short": very_short,
    }


def label_from_score(score: int) -> str:
    if score >= 70:
        return "Likely True"
    if score >= 50:
        return "Uncertain"
    if score >= 30:
        return "Misleading"
    return "Likely Fake"


def clamp_score(value: Any, default: int = 55) -> int:
    try:
        score = int(value)
    except Exception:
        score = default
    return max(0, min(100, score))


def heuristic_analysis(claim: str, content_type: str, region: str, warnings: Optional[List[str]] = None) -> Dict[str, Any]:
    patterns = detect_suspicious_patterns(claim)
    score = 75 - int(patterns["heuristic_risk_points"])
    score = max(10, min(85, score))

    red_flags = []
    if patterns["missing_source"]:
        red_flags.append("No clear original source, link, author, or official reference is provided.")
    if patterns["emotional_language"]:
        red_flags.append("The wording uses emotional or viral phrases such as: " + ", ".join(patterns["emotional_language"][:5]) + ".")
    if patterns["asks_to_share"]:
        red_flags.append("The message pressures readers to share or forward it quickly.")
    if patterns["vague_source"]:
        red_flags.append("It uses vague sourcing such as 'sources say' or 'people are saying'.")
    if patterns["exclamation_count"] >= 2 or patterns["uppercase_emphasis_words"]:
        red_flags.append("The message uses punctuation/capitalization to create urgency instead of evidence.")
    if patterns["political_or_social_terms"]:
        red_flags.append("It discusses political/social topics, so it needs extra verification before sharing.")
    if patterns["health_finance_security_terms"]:
        red_flags.append("It appears related to health, finance, safety, or security, where wrong information can cause harm.")
    if patterns["very_short"]:
        red_flags.append("The claim is very short, so there is not enough context to verify reliably.")

    if not red_flags:
        red_flags.append("No strong viral-language red flags were detected, but independent verification is still required.")

    label = label_from_score(score)
    confidence = "Medium" if patterns["word_count"] >= 20 else "Low"

    return {
        "authenticity_score": score,
        "label": label,
        "confidence": confidence,
        "reasoning": (
            "This advisory result is based on visible misinformation patterns such as source quality, emotional wording, "
            "share-pressure, missing context, and sensitivity of the topic. It is not a final truth judgement."
        ),
        "red_flags": red_flags,
        "verification_checklist": [
            "Search the exact claim text on multiple credible sources before sharing.",
            "Check whether an official organization, department, or named journalist has confirmed it.",
            "Look for the original date, location, photo/video source, and full context.",
            "Compare with at least two reputable Pakistani or international news outlets.",
            "For health, finance, disaster, election, or security claims, verify from official portals first.",
        ],
        "suggested_sources": [
            "Official government or institutional websites such as gov.pk, ECP, PTA, SBP, NDMA, police, university, or hospital portals",
            "Credible Pakistani media such as Dawn, Geo, ARY, Samaa, Express Tribune, and The News",
            "International fact-checking/news organizations such as AFP Fact Check, Reuters, AP, BBC, WHO, and Google Fact Check tools",
            "Reverse image search for screenshots, photos, and viral visuals",
        ],
        "safe_rewrite": make_safe_rewrite(claim),
        "awareness_tips": [
            "Do not forward viral content just because it sounds urgent.",
            "Be careful with screenshots because they can be edited easily.",
            "If a post asks for immediate sharing but gives no source, treat it as suspicious.",
            "For sensitive claims, wait for official confirmation before posting.",
        ],
        "suspicious_patterns": patterns,
        "warnings": warnings or [],
    }


def make_safe_rewrite(claim: str) -> str:
    short_claim = " ".join(claim.split())
    if len(short_claim) > 280:
        short_claim = short_claim[:277] + "..."
    return (
        "Unverified content is circulating about this topic: "
        f"“{short_claim}” "
        "Please do not treat it as confirmed until it is checked through reliable news outlets or official sources."
    )


# -----------------------------
# LLM provider calls
# -----------------------------

async def call_openai_chat(messages: List[Dict[str, str]]) -> Dict[str, Any]:
    api_key = os.getenv("OPENAI_API_KEY", "")
    if not api_key:
        raise RuntimeError("OPENAI_API_KEY is missing.")

    model = os.getenv("OPENAI_MODEL", "gpt-4o-mini")
    payload = {
        "model": model,
        "messages": messages,
        "temperature": 0.2,
        "response_format": {"type": "json_object"},
    }

    async with httpx.AsyncClient(timeout=45) as client:
        response = await client.post(
            "https://api.openai.com/v1/chat/completions",
            headers={"Authorization": f"Bearer {api_key}", "Content-Type": "application/json"},
            json=payload,
        )
        response.raise_for_status()
        data = response.json()
        text = data["choices"][0]["message"]["content"]
        return json.loads(text)


async def call_groq_chat(messages: List[Dict[str, str]]) -> Dict[str, Any]:
    api_key = os.getenv("GROQ_API_KEY", "")
    if not api_key:
        raise RuntimeError("GROQ_API_KEY is missing.")

    model = os.getenv("GROQ_MODEL", "llama-3.3-70b-versatile")
    payload = {
        "model": model,
        "messages": messages,
        "temperature": 0.2,
        "response_format": {"type": "json_object"},
    }

    async with httpx.AsyncClient(timeout=45) as client:
        response = await client.post(
            "https://api.groq.com/openai/v1/chat/completions",
            headers={"Authorization": f"Bearer {api_key}", "Content-Type": "application/json"},
            json=payload,
        )
        response.raise_for_status()
        data = response.json()
        text = data["choices"][0]["message"]["content"]
        return json.loads(text)


async def call_gemini_generate_content(messages: List[Dict[str, str]]) -> Dict[str, Any]:
    api_key = os.getenv("GEMINI_API_KEY", "")
    if not api_key:
        raise RuntimeError("GEMINI_API_KEY is missing.")

    model = os.getenv("GEMINI_MODEL", "gemini-2.0-flash")
    prompt_text = "\n\n".join([f"{m['role'].upper()}:\n{m['content']}" for m in messages])
    prompt_text += "\n\nReturn strict JSON only. No markdown."

    url = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent?key={api_key}"
    payload = {
        "contents": [{"parts": [{"text": prompt_text}]}],
        "generationConfig": {
            "temperature": 0.2,
            "responseMimeType": "application/json",
        },
    }

    async with httpx.AsyncClient(timeout=45) as client:
        response = await client.post(url, json=payload)
        response.raise_for_status()
        data = response.json()
        text = data["candidates"][0]["content"]["parts"][0]["text"]
        return json.loads(text)


def normalize_llm_json(raw: Dict[str, Any], claim: str, content_type: str, region: str) -> Dict[str, Any]:
    fallback = heuristic_analysis(claim, content_type, region)

    score = clamp_score(raw.get("authenticity_score"), fallback["authenticity_score"])
    label = raw.get("label") or label_from_score(score)
    if label not in ["Likely True", "Uncertain", "Misleading", "Likely Fake"]:
        label = label_from_score(score)

    confidence = raw.get("confidence") or fallback["confidence"]
    if confidence not in ["Low", "Medium", "High"]:
        confidence = fallback["confidence"]

    patterns = detect_suspicious_patterns(claim)

    # If heuristics found serious red flags, gently reduce over-optimistic LLM score.
    if patterns["heuristic_risk_points"] >= 45 and score > 60:
        score = max(45, score - 20)
        label = label_from_score(score)

    return {
        "authenticity_score": score,
        "label": label,
        "confidence": confidence,
        "reasoning": str(raw.get("reasoning") or fallback["reasoning"]),
        "red_flags": ensure_list(raw.get("red_flags"), fallback["red_flags"]),
        "verification_checklist": ensure_list(raw.get("verification_checklist"), fallback["verification_checklist"]),
        "suggested_sources": ensure_list(raw.get("suggested_sources"), fallback["suggested_sources"]),
        "safe_rewrite": str(raw.get("safe_rewrite") or fallback["safe_rewrite"]),
        "awareness_tips": ensure_list(raw.get("awareness_tips"), fallback["awareness_tips"]),
        "suspicious_patterns": patterns,
        "warnings": [],
    }


def ensure_list(value: Any, fallback: List[str]) -> List[str]:
    if isinstance(value, list):
        cleaned = [str(item).strip() for item in value if str(item).strip()]
        return cleaned[:8] if cleaned else fallback
    return fallback


async def analyze_with_provider(claim: str, content_type: str, region: str) -> Dict[str, Any]:
    provider = os.getenv("LLM_PROVIDER", "demo").lower().strip()
    allow_fallback = os.getenv("ALLOW_DEMO_FALLBACK", "true").lower() == "true"

    if os.getenv("SIMULATE_LLM_ERROR", "false").lower() == "true":
        if allow_fallback:
            result = heuristic_analysis(
                claim,
                content_type,
                region,
                warnings=["Simulated LLM API error. Demo fallback was used."]
            )
            result["is_demo_result"] = True
            return result
        raise RuntimeError("Simulated LLM API error.")

    if provider in ["demo", "local", "none", ""]:
        result = heuristic_analysis(
            claim,
            content_type,
            region,
            warnings=["Demo mode is active. Add an LLM API key for real AI analysis."]
        )
        result["is_demo_result"] = True
        return result

    messages = build_analysis_prompt(claim, content_type, region)

    try:
        if provider == "openai":
            raw = await call_openai_chat(messages)
        elif provider == "groq":
            raw = await call_groq_chat(messages)
        elif provider == "gemini":
            raw = await call_gemini_generate_content(messages)
        else:
            raise RuntimeError(f"Unsupported LLM_PROVIDER: {provider}")

        result = normalize_llm_json(raw, claim, content_type, region)
        result["is_demo_result"] = False
        return result

    except Exception as exc:
        status_code = getattr(getattr(exc, "response", None), "status_code", None)

        if status_code == 429:
            safe_error = "LLM API rate limit or quota reached. Demo fallback was used."
        elif status_code == 403:
            safe_error = "LLM API access denied. Check API key permissions."
        elif status_code == 400:
            safe_error = "LLM API request failed. Check model name or request format."
        else:
            safe_error = "LLM API error handled safely. Demo fallback was used."

        print(f"LLM provider error handled safely. Status code: {status_code}")

        if allow_fallback:
            result = heuristic_analysis(
                claim,
                content_type,
                region,
                warnings=[safe_error],
            )
            result["is_demo_result"] = True
            return result

        raise RuntimeError(safe_error)


# -----------------------------
# API routes
# -----------------------------

@app.get("/")
def root() -> Dict[str, Any]:
    return {
        "app": APP_NAME,
        "version": APP_VERSION,
        "status": "running",
        "notice": "AI analysis is advisory only. Always verify from trusted sources.",
        "routes": ["/health", "/api/analyze", "/docs"],
    }


@app.get("/health")
def health() -> Dict[str, str]:
    return {"status": "ok", "app": APP_NAME}


@app.post("/api/analyze", response_model=AnalyzeResponse)
async def analyze_content(payload: AnalyzeRequest) -> AnalyzeResponse:
    claim = payload.claim.strip()

    if len(claim) == 0:
        raise HTTPException(
            status_code=400,
            detail="Please paste content before analyzing."
        )

    if len(claim) > 12000:
        raise HTTPException(
            status_code=413,
            detail="Content is too long. Please shorten it to under 12,000 characters."
        )

    try:
        analysis = await analyze_with_provider(
            claim,
            payload.content_type,
            payload.region
        )
    except Exception:
        raise HTTPException(
            status_code=502,
            detail="AI service error. Please check API key, quota, or provider settings."
        )

    input_summary = claim[:160] + ("..." if len(claim) > 160 else "")
    provider = os.getenv("LLM_PROVIDER", "demo").lower().strip() or "demo"

    return AnalyzeResponse(
        id=f"check_{int(time.time() * 1000)}",
        analyzed_at=int(time.time()),
        app_notice="AI result is advisory only. Do not treat it as 100% truth detection.",
        input_summary=input_summary,
        content_type=payload.content_type,
        authenticity_score=analysis["authenticity_score"],
        label=analysis["label"],
        confidence=analysis["confidence"],
        reasoning=analysis["reasoning"],
        red_flags=analysis["red_flags"],
        verification_checklist=analysis["verification_checklist"],
        suggested_sources=analysis["suggested_sources"],
        safe_rewrite=analysis["safe_rewrite"],
        awareness_tips=analysis["awareness_tips"],
        suspicious_patterns=analysis["suspicious_patterns"],
        llm_provider=provider,
        is_demo_result=bool(analysis.get("is_demo_result", False)),
        warnings=analysis.get("warnings", []),
    )

@app.get("/api/sample-output")
def sample_output() -> Dict[str, Any]:
    sample_claim = "URGENT! Government has announced free laptops for every student. Share this link now before midnight!"
    return heuristic_analysis(sample_claim, "WhatsApp Forward", "Pakistan")
