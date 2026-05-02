# 25–30 Page Report Outline  
## Project: AI Content Verification & Fake News Detector

> Recommended length: 25–30 pages including screenshots, diagrams, tables, and references.

## Title Page — 1 page

Include:

- Project title
- Student/group member names
- Roll numbers
- Department
- Semester
- Subject
- Teacher name
- University/campus
- Submission date
- GitHub link
- Frontend Vercel link
- Backend Vercel link

## Abstract — 1 page

Explain the problem of fake news and viral misinformation among students and social media users in Pakistan. Summarize the proposed AI-powered solution, technology stack, major features, and advisory nature of the system.

## Table of Contents — 1 page

Include all headings and page numbers.

## Chapter 1: Introduction — 2 pages

### 1.1 Background

Discuss how people receive unverified content through WhatsApp, Facebook, TikTok, YouTube, X/Twitter, Instagram, and screenshots.

### 1.2 Local Problem Context

Explain why this is important in Pakistan:

- viral WhatsApp forwards
- edited screenshots
- political rumors
- health misinformation
- scholarship/job scams
- disaster or security rumors
- university/student announcements

### 1.3 Problem Statement

Students and general users often share content without checking authenticity.

### 1.4 Project Goal

Build an AI-powered advisory web app that detects misinformation risk patterns and guides users toward verification.

### 1.5 Scope

The app analyzes pasted text content. It does not guarantee truth and does not store user data on a backend database.

## Chapter 2: Literature Review — 3 pages

### 2.1 Fake News and Misinformation

Define fake news, misleading content, rumors, satire, manipulated context, and propaganda.

### 2.2 Social Media Misinformation Patterns

Discuss emotional language, urgency, fear, hate, missing source, vague evidence, and share-pressure.

### 2.3 AI and LLMs for Text Analysis

Explain how LLMs can analyze text patterns, summarize evidence, and generate safer wording.

### 2.4 Limitations of AI Fact Checking

Explain hallucination risk, bias, missing real-time information, and the need for external verification.

### 2.5 Existing Systems

Mention fact-checking websites, news verification teams, and social media platform moderation.

## Chapter 3: Proposed System — 3 pages

### 3.1 System Overview

The user pastes content, backend analyzes it with LLM and heuristic scoring, frontend displays dashboard, and history is saved locally.

### 3.2 Main Features

- claim input
- analyze button
- authenticity score
- final label
- red flags
- AI reasoning
- verification checklist
- suggested sources
- safe rewrite
- local history

### 3.3 Target Users

- students
- social media users
- university societies
- teachers
- general public

### 3.4 Advisory Disclaimer

The app is a decision-support tool, not a final truth authority.

### 3.5 Why No Server Database

To protect privacy and keep the app general, previous checks are stored only in browser localStorage.

## Chapter 4: System Requirements — 2 pages

### 4.1 Functional Requirements

List all user-facing functions.

### 4.2 Non-Functional Requirements

- usability
- responsive design
- privacy
- reliability
- security
- maintainability

### 4.3 Hardware/Software Requirements

Mention browser, Python, Node.js, FastAPI, React, Tailwind, Vercel.

## Chapter 5: System Architecture — 3 pages

### 5.1 Architecture Diagram

Suggested diagram:

```txt
User Browser
  ↓
React + Tailwind Frontend
  ↓
FastAPI Backend
  ↓
Prompt Builder + Scoring Module
  ↓
LLM Provider: Groq / OpenAI / Gemini
  ↓
Structured JSON Result
  ↓
Result Dashboard + localStorage History
```

### 5.2 Frontend Architecture

Describe components:

- App.jsx
- ResultDashboard.jsx
- ScoreRing.jsx
- api.js
- history.js

### 5.3 Backend Architecture

Describe:

- FastAPI routes
- Pydantic validation
- prompt builder
- LLM service
- heuristic scoring
- error handling

### 5.4 Data Flow

Explain request/response flow.

### 5.5 Storage Flow

History saved in localStorage only.

## Chapter 6: LLM Prompt Engineering — 3 pages

### 6.1 Prompt Goals

The prompt asks the model to analyze source quality, emotional manipulation, missing context, sensitive-topic risk, and safe rewrite.

### 6.2 Fake News Analysis Prompt

Explain system prompt and user prompt.

### 6.3 Red Flag Detection Prompt

Explain how red flags are generated.

### 6.4 Authenticity Scoring Prompt

Explain 0–100 score scale.

### 6.5 Safe Rewrite Prompt

Explain how the app rewrites content responsibly.

### 6.6 Verification Checklist Prompt

Explain checklist generation.

## Chapter 7: Implementation Details — 4 pages

### 7.1 Frontend Implementation

Discuss React state, form input, fetch API, dashboard cards, responsive dark theme.

### 7.2 Backend Implementation

Discuss FastAPI endpoints, request validation, CORS, providers.

### 7.3 Heuristic Scoring Module

Explain emotional words, missing source, share pressure, uppercase, punctuation, short claims, sensitive topics.

### 7.4 LLM Provider Integration

Explain demo, Groq, OpenAI, and Gemini modes.

### 7.5 Error Handling

Explain empty input, long input, API key errors, fallback mode.

### 7.6 History Storage

Explain localStorage and privacy benefit.

## Chapter 8: User Interface Design — 2 pages

### 8.1 Dark Theme

Explain color palette, cards, gradients, score ring, readability.

### 8.2 Screens

Include screenshots:

- home page
- input area
- result dashboard
- red flags
- verification checklist
- history page

### 8.3 Responsiveness

Explain mobile and desktop support.

## Chapter 9: Testing — 3 pages

### 9.1 Test Strategy

The app is tested through backend unit/API tests and manual UI tests.

### 9.2 Test Cases Table

| Test Case | Input | Expected Output |
|---|---|---|
| Empty claim | blank text | validation error |
| Very short claim | 2–3 words | low confidence/uncertain |
| Emotional viral message | urgent/share now | red flags shown |
| Political/social claim | political rumor | extra caution |
| API error | simulated error | graceful fallback |
| Long article | large text | valid analysis |

### 9.3 Testing Results

Attach screenshots of terminal test results.

## Chapter 10: Deployment — 2 pages

### 10.1 Backend Deployment on Vercel

Explain root directory `backend`, environment variables, and deployed API URL.

### 10.2 Frontend Deployment on Vercel

Explain root directory `frontend`, `VITE_API_BASE_URL`, and deployed UI URL.

### 10.3 Environment Variables

Include table of variables.

## Chapter 11: Sample Input and Output — 2 pages

Add the sample claim and generated output from `sample_input_output.md`.

## Chapter 12: Limitations — 1 page

Discuss:

- no 100% truth detection
- no live search by default
- no image/video OCR in current version
- LLM bias and hallucination
- limited context
- breaking news uncertainty

## Chapter 13: Ethical Considerations and Bias Handling — 1 page

Discuss neutral language, privacy, sensitive topics, multiple sources, avoiding harm, and advisory output.

## Chapter 14: Future Improvements — 1 page

Include:

- web/news search
- OCR screenshot upload
- Urdu support
- source credibility graph
- browser extension
- PDF export
- teacher/admin awareness dashboard
- optional cloud database

## Conclusion — 1 page

Summarize the project, learning outcomes, real-world usefulness, and future potential.

## References — 1 page

Add references for:

- FastAPI documentation
- React documentation
- Tailwind CSS documentation
- Vercel documentation
- OpenAI/Gemini/Groq API documentation
- credible misinformation/fact-checking resources
