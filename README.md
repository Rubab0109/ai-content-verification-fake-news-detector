# AI Content Verification & Fake News Detector

A complete dark-theme full-stack web application for checking misinformation risk patterns in news claims, WhatsApp forwards, social media posts, captions, screenshot text, and articles.

The project is designed for students and social media users in Pakistan who often receive viral content without reliable sources. It gives an **advisory AI analysis**, not a 100% truth/fake judgement.

## Key Features

- Paste any content: news claim, article, caption, WhatsApp forward, screenshot text, political/social claim, health claim
- LLM-powered fake news analysis with optional providers: Groq, OpenAI, Gemini
- Demo mode works without API key using a rule-based scoring fallback
- Authenticity score from 0–100
- Labels: Likely True, Uncertain, Misleading, Likely Fake
- Red flags section
- AI reasoning section
- Verification checklist
- Suggested reliable sources
- Safe rewritten version for responsible sharing
- User awareness tips
- Browser-only history page using `localStorage`
- No SQL database and no server-side content storage
- Modern responsive dark theme using React + Tailwind
- FastAPI backend with tests
- Vercel-ready frontend and backend

## Important Disclaimer

This app does **not** prove that a claim is true or false. AI can make mistakes and may have limited context. The result is advisory only. Users should verify sensitive content from trusted official sources and credible news organizations.

## Project Structure

```txt
ai_content_verification_fake_news_detector/
├── backend/
│   ├── app.py
│   ├── requirements.txt
│   ├── vercel.json
│   ├── .env.example
│   └── tests/
│       └── test_app.py
├── frontend/
│   ├── index.html
│   ├── package.json
│   ├── vercel.json
│   ├── .env.example
│   ├── tailwind.config.js
│   ├── postcss.config.js
│   └── src/
│       ├── App.jsx
│       ├── main.jsx
│       ├── styles.css
│       ├── lib/
│       │   ├── api.js
│       │   └── history.js
│       └── components/
│           ├── ResultDashboard.jsx
│           └── ScoreRing.jsx
├── .env.example
├── report_outline.md
├── demo_video_script.md
├── sample_input_output.md
└── refined_project_prompt.md
```

## Technology Stack

| Layer | Technology |
|---|---|
| Frontend | React.js, Vite, Tailwind CSS |
| Backend | FastAPI |
| LLM | Groq / OpenAI / Gemini / Demo fallback |
| Storage | Browser `localStorage` only |
| Testing | Pytest + FastAPI TestClient |
| Deployment | Vercel for frontend and backend |

## Why No Database?

The project is intentionally general and privacy-friendly. It does not store user claims on a backend database. History is saved only in the user's browser through `localStorage`.

For an assignment, this still satisfies the storage concept because the app stores previous checks locally, but avoids making the project look like a database management system.

## Backend Setup

Open terminal in the `backend` folder:

```bash
cd backend
python -m venv venv
```

Activate virtual environment on Windows PowerShell:

```bash
venv\Scripts\activate
```

If activation is blocked, run:

```bash
Set-ExecutionPolicy -Scope CurrentUser RemoteSigned
venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Create environment file:

```bash
copy .env.example .env
```

Run backend:

```bash
uvicorn app:app --reload
```

Open:

```txt
http://127.0.0.1:8000
http://127.0.0.1:8000/docs
```

## LLM Provider Setup

Default mode:

```env
LLM_PROVIDER=demo
```

Demo mode needs no API key and is useful for class presentation.

For Groq:

```env
LLM_PROVIDER=groq
GROQ_API_KEY=your_groq_api_key
GROQ_MODEL=llama-3.3-70b-versatile
```

For OpenAI:

```env
LLM_PROVIDER=openai
OPENAI_API_KEY=your_openai_api_key
OPENAI_MODEL=gpt-4o-mini
```

For Gemini:

```env
LLM_PROVIDER=gemini
GEMINI_API_KEY=your_gemini_api_key
GEMINI_MODEL=gemini-2.0-flash
```

## Frontend Setup

Open another terminal in the `frontend` folder:

```bash
cd frontend
npm install
```

Create environment file:

```bash
copy .env.example .env
```

Make sure `.env` has:

```env
VITE_API_BASE_URL=http://127.0.0.1:8000
```

Run frontend:

```bash
npm run dev
```

Open the Vite URL shown in terminal, usually:

```txt
http://localhost:5173
```

## Testing

Run backend tests from the backend folder:

```bash
pytest
```

Included tests:

1. Empty claim
2. Very short claim
3. Emotional viral message
4. Political/social claim
5. API error fallback
6. Long article

## Vercel Deployment

### Backend on Vercel

Deploy the `backend/` folder as a separate Vercel project.

1. Push project to GitHub.
2. Open Vercel dashboard.
3. Import the repository.
4. Choose `backend` as root directory.
5. Add environment variables in Vercel:
   - `LLM_PROVIDER`
   - selected API key, for example `GROQ_API_KEY`
   - `ALLOW_DEMO_FALLBACK=true`
   - `CORS_ORIGINS=*` initially, or your frontend URL later
6. Deploy.
7. Copy backend URL, for example:

```txt
https://your-backend-project.vercel.app
```

### Frontend on Vercel

Deploy the `frontend/` folder as another Vercel project.

1. Import same GitHub repository again.
2. Choose `frontend` as root directory.
3. Add environment variable:

```env
VITE_API_BASE_URL=https://your-backend-project.vercel.app
```

4. Build command:

```bash
npm run build
```

5. Output directory:

```txt
dist
```

6. Deploy.

## API Endpoints

### `GET /`

Returns app status.

### `GET /health`

Returns health status.

### `POST /api/analyze`

Request:

```json
{
  "claim": "URGENT! Share this now...",
  "content_type": "WhatsApp Forward",
  "region": "Pakistan"
}
```

Response includes:

- authenticity score
- label
- confidence
- reasoning
- red flags
- verification checklist
- suggested sources
- safe rewrite
- awareness tips
- suspicious patterns
- warnings

## LLM Working Explanation

The backend builds a careful misinformation-analysis prompt and asks the selected LLM provider to return strict JSON. The prompt asks the model to check:

- source quality
- missing context
- emotional manipulation
- urgency and pressure to share
- vague claims
- exaggeration
- sensitive topic risks
- safe rewriting

A heuristic scoring module also checks visible patterns such as viral wording, missing source, uppercase emphasis, and share-pressure. If the LLM fails or no API key is available, the app still works in demo mode using this rule-based fallback.

## Limitations

- The app cannot guarantee truth or falsehood.
- It does not perform live web verification by default.
- It may miss context from images, videos, or private groups.
- AI models can be biased or inaccurate.
- Some true breaking news may initially look suspicious because official sources are not available yet.
- Some fake content may look professional and avoid obvious red flags.

## Bias Handling

- The app avoids declaring absolute truth.
- It recommends verifying from multiple source types.
- It treats political, religious, ethnic, health, finance, and security claims with extra caution.
- It uses neutral safer rewriting instead of amplifying the claim.
- It separates “risk indicators” from final truth.

## Future Improvements

- Add live web/news search module
- Add reverse image search helper
- Add OCR for screenshot uploads
- Add Urdu/Roman Urdu support improvements
- Add browser extension
- Add source credibility scoring
- Add shareable PDF report
- Add Supabase/Turso database only if server-side history is required
