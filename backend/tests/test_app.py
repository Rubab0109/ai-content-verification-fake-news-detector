import os

from fastapi.testclient import TestClient

from app import app

client = TestClient(app)


def test_empty_claim_validation():
    response = client.post("/api/analyze", json={"claim": "   "})
    assert response.status_code in (400, 422)


def test_very_short_claim():
    response = client.post("/api/analyze", json={"claim": "Aliens landed"})
    assert response.status_code == 200
    data = response.json()
    assert data["authenticity_score"] <= 85
    assert "very_short" in data["suspicious_patterns"]


def test_emotional_viral_message():
    claim = "URGENT breaking news!!! Share now! Government is giving free money to everyone through this unknown link."
    response = client.post("/api/analyze", json={"claim": claim, "content_type": "WhatsApp Forward"})
    assert response.status_code == 200
    data = response.json()
    assert data["label"] in ["Misleading", "Likely Fake", "Uncertain"]
    assert len(data["red_flags"]) > 0


def test_political_social_claim():
    claim = "A political party has secretly cancelled all university exams in Pakistan according to sources."
    response = client.post("/api/analyze", json={"claim": claim, "content_type": "Political Claim"})
    assert response.status_code == 200
    data = response.json()
    assert data["suspicious_patterns"]["political_or_social_terms"]


def test_api_error_fallback(monkeypatch):
    monkeypatch.setenv("LLM_PROVIDER", "openai")
    monkeypatch.setenv("SIMULATE_LLM_ERROR", "true")
    monkeypatch.setenv("ALLOW_DEMO_FALLBACK", "true")
    response = client.post("/api/analyze", json={"claim": "Breaking viral claim with no source. Share quickly!"})
    assert response.status_code == 200
    data = response.json()
    assert data["is_demo_result"] is True
    assert data["warnings"]
    monkeypatch.delenv("SIMULATE_LLM_ERROR", raising=False)


def test_long_article():
    claim = " ".join(["This is a long article discussing a public issue without a named source."] * 100)
    response = client.post("/api/analyze", json={"claim": claim, "content_type": "Article"})
    assert response.status_code == 200
    data = response.json()
    assert data["suspicious_patterns"]["word_count"] > 100
