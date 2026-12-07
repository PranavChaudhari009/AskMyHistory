# BrowseTracker-AI — Project Context for AI Coding Agents

## What this project is
BrowseTracker-AI is a local-first, privacy-focused "browsing memory" app. It collects a user's browser history, stores it locally, and lets them (1) see visual analytics about their browsing and (2) chat with their history in natural language.

Planned distribution: a Chrome (MV3) extension that streams history to a local backend, plus a 1-click Windows desktop installer (.exe) that bundles the backend and dashboard. Closed-source for now; users will download the .exe from a landing page. Free for users.

Owner: a university student building this solo. Target v1.0 during Nov 1–30, 2026, plus a LinkedIn demo video. Prototype already exists (~65% done). The owner writes the backend themselves; the agent may help with research, review, and frontend work. Ask before making large backend rewrites.

## Current state (prototype, working)
- Backend: FastAPI + SQLAlchemy + PostgreSQL + ChromaDB (path: `Backend/`)
  - Dual-engine query router: Gemini decides whether a chat question goes to PostgreSQL (dates, counts, time ranges) or ChromaDB (semantic/topic search).
  - `services/analytics_service.py`, `services/category_service.py`, `services/rag_services.py`
  - `router/analytics.py`, `main.py` with endpoints: `/api/chat`, `/overview`, `/top-websites`, `/categories`, `/hourly-activity`, `/streak`, `/insights`
  - History is currently ingested by copying Chrome's local SQLite history file (`History_copy`).
- Frontend: React (Vite) + Tailwind CSS v4 + Recharts + Axios + Lucide
  - `ChatBox.jsx` (chat UI), `AnalyticsPage.jsx` (stat cards, top sites bar chart, category pie, hourly heatmap, streak cards, skeleton loaders, dark/light mode)
- Local repo root on the owner's machine: `c:\browser-tracker-AI` (Windows). Verify actual layout by reading the repo; don't trust this file over the code.

## Roadmap to v1.0 (not yet built)
### Phase 1 — Privacy & data hygiene (highest priority)
- `Backend/services/privacy_service.py`: domain blacklist (banking, OAuth/login portals, password-reset, health sites, localhost) + regex redaction of emails, credit-card numbers, API keys/bearer tokens, sensitive query params — applied BEFORE anything is written to PostgreSQL or ChromaDB.
- Retention engine: user-selectable 90 / 180 / 240 days / keep forever; daily APScheduler purge of expired SQL rows and Chroma vectors.
- Privacy control panel in React: pause-tracking toggle, custom domain exclusion list, "clear all data" button.
### Phase 2 — Search quality
- Local embeddings (sentence-transformers all-MiniLM-L6-v2, or FastEmbed/ONNX to keep the installer small) so indexing costs zero LLM tokens.
- Separate search queries (`?q=` from Google/Bing etc.) into a dedicated `searches` table vs. read pages in ChromaDB.
- Metadata-filtered RAG (domain, category, date range) driven by the Gemini router.
- Noise filtering: ignore very short visits, dedupe repeat URLs (increment visit_count, embed once).
### Phase 3 — Ingestion & packaging
- Chrome extension (Manifest V3): `background.js` listens to `chrome.history.onVisited`, filters/sanitizes, POSTs to `http://localhost:8000/api/history`; popup with pause toggle, blacklist-current-site, quick search (Alt+S).
- Day-1 onboarding import: `POST /api/history/import` for the past 90 days via `chrome.history.search` (gives titles/URLs/timestamps/visit counts only — no page text, so vector search fills in as pages are revisited).
- Settings page: Gemini API key (BYOK), retention, email digest settings.
- Weekly AI email digest (APScheduler + Resend or SMTP): top topics, active time, focus score, top pages.
- Packaging: PyInstaller (backend) + Tauri or Electron wrapper → single Windows installer. Aim for ~100–150 MB. Consider SQLite instead of PostgreSQL for the packaged build, since requiring end users to install PostgreSQL defeats "1-click install" (open design question — research and recommend).
### Later ideas
Focus-vs-distraction score, topic clusters, smart session restore, compare-pages, markdown research export, Bloom-filter no-result precheck, offline HTML snapshots, optional encryption of local data.

## Key design decisions
- Everything local: no browsing data leaves the machine. The only outbound call is to the LLM with the user's question + retrieved context.
- BYOK: users supply their own free Gemini API key, stored locally. NEVER embed the owner's API key in code, extension, or installer. Optional local Ollama mode for power users (too heavy as a default).
- Embeddings are local; Gemini is used only for routing and answer synthesis.
- No telemetry, no ad trackers on the landing page.

## Competitor context
Main benchmark: TraceMind (Chrome/Edge/Brave extension; semantic + keyword search in-browser via Transformers.js/IndexedDB; Free + Pro $5/mo or $50/yr; Pro has notes/pins/HD screenshots/unlimited excludes/analytics/AES-256 backups). Others: Heyday, Microsoft Recall, Memex, Rewind, SurfMind, MyMind, plain Chrome history.
Intended differentiators: SQL+vector dual routing (exact date/count questions), free visual analytics dashboard, multi-browser aggregation, weekly email digest, active redaction + retention controls.

## Unverified claims — research these, don't assume
- Whether Chrome's built-in "History search, powered by AI" is unavailable in India (earlier conversation asserted yes; not verified).
- TraceMind's exact features/pricing (taken from the owner's pasted spec; check the live site).
- Installer size estimates, Gemini free-tier rate limits (check current official docs).
- Multi-browser aggregation: Chrome-family extensions share the MV3 API, but Firefox/Arc/Safari need separate work; verify feasibility before promising.

## How to work with me
- Research tasks: cite sources, flag uncertainty, give a recommendation with trade-offs.
- Before coding: read the existing code, summarize what you found, propose a short plan, then implement in small reviewable steps.
- Explain non-obvious choices briefly; the owner is learning and wants to understand the code.
- Windows is the primary target OS. Keep dependencies lightweight.
- Never commit secrets (.env, API keys) and never add telemetry.
