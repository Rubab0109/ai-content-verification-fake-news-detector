# Refined Prompt for This Project

You are a professional AI engineer and full-stack developer.

Build a complete working web application named **AI Content Verification & Fake News Detector**.

The app should verify any type of pasted text content, including:

- news claims
- WhatsApp forwards
- social media posts
- captions
- article text
- screenshot text copied by user
- political/social claims
- health claims
- scholarship/job/scam messages
- disaster/security rumors

The app should be general and should not look like a database project. Do not use a SQL database. Store previous checks only in the user's browser using localStorage.

Main goal:

Students and social media users in Pakistan often share unverified viral content. The app should help them detect suspicious fake-news patterns and learn how to verify content before sharing.

Technology stack:

- Frontend: React.js + Tailwind CSS + Vite
- Backend: FastAPI
- LLM API: Groq, OpenAI, or Gemini
- Storage: browser localStorage only
- Deployment: Vercel for frontend and backend
- Environment variables for API keys

Frontend requirements:

- modern dark theme
- responsive design
- claim/content input box
- content type selector
- analyze button
- result dashboard
- authenticity score card
- final label
- red flags section
- AI reasoning section
- verification checklist
- suggested verification sources
- safe sharing recommendation
- awareness tips
- browser-only history page

Backend requirements:

- FastAPI API endpoint `/api/analyze`
- input validation
- LLM prompt builder
- LLM service for Groq/OpenAI/Gemini
- demo fallback mode when API key is missing
- heuristic scoring module
- safe JSON response
- API error handling
- CORS support for frontend

AI output requirements:

- authenticity score from 0–100
- label: Likely True, Uncertain, Misleading, Likely Fake
- confidence: Low, Medium, High
- reasoning
- red flags
- verification checklist
- suggested reliable sources
- safe rewritten version
- awareness tips

Important safety rule:

Never claim 100% truth detection. Always show that AI analysis is advisory and users must verify from official or trusted sources.

Deliverables:

- frontend/
- backend/
- README.md
- .env.example
- report_outline.md
- demo_video_script.md
- sample_input_output.md
- testing files

Make the code clean, beginner-friendly, deployable, and well-commented.
