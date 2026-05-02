# Demo Video Script — 5 to 7 Minutes

## 0:00–0:30 — Introduction

Assalam-o-Alaikum. My project name is **AI Content Verification & Fake News Detector**.  
This web app helps students and social media users check suspicious news, WhatsApp forwards, screenshots, captions, and article text before sharing.

The local problem is that many people in Pakistan forward viral content without verifying it from trusted sources.

## 0:30–1:10 — Problem Explanation

Fake news can create panic, political confusion, health misinformation, financial scams, and wrong university announcements.  
Our app does not claim 100% truth detection. It gives an advisory AI report and tells users how to verify content responsibly.

## 1:10–1:50 — Technology Stack

The frontend is built with React.js and Tailwind CSS.  
The backend is built with FastAPI.  
The AI integration supports Groq, OpenAI, or Gemini API.  
For demo and backup, the project also includes a rule-based fallback mode.  
History is stored only in browser localStorage, so no private claim is saved on a server database.

## 1:50–2:40 — UI Walkthrough

This is the modern dark theme home page.  
Here the user can paste any type of content.  
The content type can be selected as general content, WhatsApp forward, social media post, article, political claim, health claim, or screenshot text.  
The local context can be Pakistan or global.

## 2:40–3:40 — Live Demo Input

Now I will paste a sample viral message:

"URGENT! Government has announced free scholarships and laptops for every student. Share this message now before midnight or your name will not be included."

Now I click **Analyze Content**.

## 3:40–4:50 — Result Explanation

The result dashboard shows:

- authenticity score
- final label
- confidence level
- red flags
- AI reasoning
- verification checklist
- suggested sources
- safe rewritten version
- user awareness tips

The app highlights problems such as missing source, emotional language, urgency, and pressure to share.

## 4:50–5:30 — History Page

Now I open the History page.  
The previous checks are saved in the browser using localStorage.  
This means the app does not need a database and does not store user content on the backend.

## 5:30–6:10 — Backend Explanation

The backend receives the claim, validates input, builds an LLM prompt, checks suspicious patterns, calls the selected AI provider, and returns structured JSON to the frontend.

If the API key is missing or the API fails, the app handles the error safely and can use demo fallback mode.

## 6:10–6:40 — Limitations

This app cannot guarantee whether a claim is fully true or false.  
It does not perform live web verification by default.  
Users must verify sensitive information from official sources and credible news outlets.

## 6:40–7:00 — Closing

In conclusion, this project solves a real local problem by promoting responsible digital behavior and helping users verify content before sharing.  
Thank you.
