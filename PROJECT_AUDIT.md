# VinyaOS — Repository Audit (`PROJECT_AUDIT.md`)

Audit of all **18 original public project repositories** under [`Vinyaaggarwal`](https://github.com/Vinyaaggarwal), based on direct inspection of source code, dependency manifests, Docker configurations, tests, commit history, and documentation.

> **Exclusions (per audit scope):**
> - `Vinyaaggarwal` — Special GitHub profile README repository (not counted as an engineering application).
> - `Expense-tracker` — Private repository (excluded from public profile content).
> - `forage-midas` — Forked JPMorgan Chase Forage repository (excluded from original project showcases; Java is not claimed as an established skill from this fork).

---

## Audit Summary Matrix

| # | Repository | Engineering Domain | Complexity | Docs Quality | Deployment | Profile Placement |
|---|---|---|---|---|---|---|
| 1 | [Tomato-Live](https://github.com/Vinyaaggarwal/Tomato-Live) | Backend Infrastructure | High | High | Docker Compose (local/self-host) | Featured (`tomatolive.service`) |
| 2 | [autonomous-3d-navigation-agent](https://github.com/Vinyaaggarwal/autonomous-3d-navigation-agent) | Autonomous Intelligence | High | High | CLI / Python package | Featured (`navigator3d.agent`) |
| 3 | [InternX](https://github.com/Vinyaaggarwal/InternX) | Backend & Applied AI | High | Medium (DB mismatch) | Docker Compose + CI/CD | Featured (`internx.service`) |
| 4 | [Live-Syntax](https://github.com/Vinyaaggarwal/Live-Syntax) | Developer Tools | High | High | Local / Self-hosted | Featured (`livesyntax.exe`) |
| 5 | [PathMaster-Pro](https://github.com/Vinyaaggarwal/PathMaster-Pro) | Algorithms & Systems | High | High | Static Web / C++ CMake / CLI | Featured (`pathmaster.exe`) |
| 6 | [Voice_Track](https://github.com/Vinyaaggarwal/Voice_Track) | Voice AI & Safety | High | High | Vercel (`voice-track.vercel.app`) | Featured (`scamsaathi.ai`) |
| 7 | [Skill-Bridge](https://github.com/Vinyaaggarwal/Skill-Bridge) | Full-stack & Real-time Systems | Medium-High | High | Local / MERN | Featured (`skillbridge.app`) |
| 8 | [Perry](https://github.com/Vinyaaggarwal/Perry) | Applied AI & Desktop Utility | Medium-High | Medium | Local Streamlit | Featured (`perry.ai`) |
| 9 | [price-tracker](https://github.com/Vinyaaggarwal/price-tracker) | Automation & Data Engineering | Medium | High | Local / Supabase | Featured (`pricetracker.service`) |
| 10 | [urja-meter-api](https://github.com/Vinyaaggarwal/urja-meter-api) | API Integration | Medium-High | High | Local / OpenAPI | Secondary Catalog (`backend-services`) |
| 11 | [real-time-object-tracking-opencv](https://github.com/Vinyaaggarwal/real-time-object-tracking-opencv) | Computer Vision | Medium | High | Streamlit | Secondary Catalog (`machine-learning-labs`) |
| 12 | [personalized-news-recommendation](https://github.com/Vinyaaggarwal/personalized-news-recommendation) | Machine Learning | Medium | High | Streamlit | Secondary Catalog (`machine-learning-labs`) |
| 13 | [vera](https://github.com/Vinyaaggarwal/vera) | Deterministic Decision Engine | High | High | FastAPI HTTP service | Reclassified (`backend-services`) |
| 14 | [Altern](https://github.com/Vinyaaggarwal/Altern) | Developer Tools & AI Translation | High | High | FastAPI + WebSocket | Reclassified (`developer-tools`) |
| 15 | [redrob-ranker-](https://github.com/Vinyaaggarwal/redrob-ranker-) | Machine Learning / Retrieval | High | High | Streamlit / CLI | Reclassified (`machine-learning-labs`) |
| 16 | [spend-scope-ai](https://github.com/Vinyaaggarwal/spend-scope-ai) | Frontend / Web Prototype | Low (early prototype) | Low (default template) | Next.js dev | Reclassified (`developer-tools`) |
| 17 | [Podcaster_crew](https://github.com/Vinyaaggarwal/Podcaster_crew) | Uninitialized / Empty | N/A | None | None | `additional-packages` (Empty Repo) |
| 18 | [Portfolio](https://github.com/Vinyaaggarwal/Portfolio) | Frontend / Personal Site | Medium | Low (Vite template) | Vercel | Dock (`portfolio.exe`) |

---

## Detailed Repository Audits

### 1. `Tomato-Live`
- **Verified URL:** https://github.com/Vinyaaggarwal/Tomato-Live
- **Project Purpose:** Real-time food delivery and rider dispatch platform with Customer, Restaurant, Rider, and Admin Ops portals.
- **Actual Tech Stack:** Python 3.12, FastAPI, SQLAlchemy (async) + `asyncpg` + Alembic, PostgreSQL 16, Redis 7 (Streams, GEO, Pub/Sub), React 18, TypeScript, Tailwind CSS, Leaflet, Recharts, Docker Compose, Pytest.
- **Implemented Features:**
  - Order state machine (`order_service.py`), idempotency keys, and HMAC-verified payment webhooks (`payment_service.py`).
  - Transactional outbox (`ORDER_READY_FOR_DISPATCH`) publishing to Redis Streams (`stream:dispatch`) consumed by `dispatch_worker.py`.
  - Concurrency control using PostgreSQL `WITH FOR UPDATE` row locking (`dispatch_service.py`) to prevent duplicate rider assignments.
  - Rider capacity checks, 30-second offer expiration, and stale job recovery.
  - Live GPS tracking via Redis GEO (`location_service.py`), approximate ETA calculation, and Server-Sent Events (`tracking.py`).
  - AI customer support agent (`ai/support_agent.py`) with LLM tool-calling (`get_order_details`, `get_order_tracking`, `get_order_payment_status`, `get_order_delay_reason`).
  - Unit and concurrency integration tests (`backend/tests/`).
- **Documentation Inconsistencies:** None observed; architecture diagram and README match the codebase.

### 2. `autonomous-3d-navigation-agent`
- **Verified URL:** https://github.com/Vinyaaggarwal/autonomous-3d-navigation-agent
- **Project Purpose:** LLM-orchestrated autonomous 3D drone navigation agent in bounded environments with axis-aligned rectangular obstacles (AABBs).
- **Actual Tech Stack:** Python, Pydantic v2, NumPy, OpenAI SDK, Ollama HTTP client, `jsonschema`, Pytest.
- **Implemented Features:**
  - **LLM Orchestration (`agent/`):** Natural-language constraint parsing, tool-calling loop, persistent `--session` state across multi-turn follow-ups, and JSONL execution logging.
  - **Deterministic Tools (`tools/`):** Exact analytical piecewise-quadratic segment-to-AABB distance/intersection (`geometry.py`), 3D visibility graph + Dijkstra, clearance-weighted 3D grid A*, directional detours (`route_generator.py`), independent validation & bidirectional distinctness checks (`route_validator.py`), metric calculation (`route_metrics.py`), route ranking (`route_ranker.py`), and cell-decomposition infeasibility proof.
  - **Automated Tests (`tests/`):** Offline pytest suite (`test_geometry.py`, `test_route_generation.py`, `test_route_validation.py`, `test_agent_e2e.py`) using `StubLLMClient`.
- **Verification Caveat:** Automated E2E tests use `StubLLMClient` offline; live OpenAI/Ollama execution requires external API keys/local runtime and was not executed during this static audit.

### 3. `InternX`
- **Verified URL:** https://github.com/Vinyaaggarwal/InternX
- **Project Purpose:** AI-powered career intelligence platform, ATS resume builder/scorer, and job recommendation engine.
- **Actual Tech Stack:** Python 3.10+, FastAPI, MongoDB (Motor async driver + PyMongo), PyTorch, SentenceTransformers (`all-MiniLM-L6-v2`), spaCy, Scikit-learn, PyMuPDF, Groq API, React 18, Vite, Framer Motion, Docker Compose, GitHub Actions CI/CD.
- **Implemented Features:**
  - FastAPI backend (`backend/main.py`) with JWT + role-based auth (`backend/auth/`).
  - ATS resume scoring microservice (`ats_scorer/`) and backend scoring/grammar/PDF export services.
  - RAG/LLM-assisted professional bio generation (`bio_generator.py`).
  - LinUCB contextual bandit job recommendations (`linucb_bandit.py`) and PyTorch applicant ranking (`applicant_ranker.py`).
  - External job search integration (`routes/external_jobs.py`, `services/job_search.py`).
- **Documentation Inconsistencies:**
  - **Database mismatch:** The GitHub repository description states *"Built with Python, PostgreSQL, and PyTorch"*, whereas `backend/database.py`, `backend/requirements.txt` (`motor==3.7.1`, `pymongo==4.16.0`), and `docker-compose.yml` (`mongo:6.0`) actually implement **MongoDB** (with no SQL/PostgreSQL driver in use).
  - Root `README.md` focuses only on the ATS Resume Builder frontend/setup, omitting the ML/RL/bandit services present in `backend/` and `ats_scorer/`.

### 4. `Live-Syntax`
- **Verified URL:** https://github.com/Vinyaaggarwal/Live-Syntax
- **Project Purpose:** Unified collaborative cloud IDE (`Live Syntax`) and AI code translator + local execution playground (`Altern`).
- **Actual Tech Stack:** React 18, CodeMirror, Socket.IO, Node.js, Express, MongoDB (Mongoose), Python, FastAPI, WebSockets, PyTorch, Transformers (`deepseek-coder-1.3b-instruct`).
- **Implemented Features:**
  - Real-time collaborative multi-file/folder editor with Socket.IO, monotonic file versioning, and WebRTC support.
  - Code translation across **C++, Java, Python, JavaScript, and TypeScript** using local `deepseek-coder-1.3b-instruct` / Ollama with LRU caching, non-blocking health probes, and an AST/rule-based structural fallback (`engine_v2.py`).
  - Batch (`POST /execute`) and interactive WebSocket (`/ws/execute`) code execution runners with execution timeouts.
- **Security/Isolation Caveat:** Execution runs via local subprocesses with timeouts and a Node.js stdin/stdout shim—not a container-isolated or hardened multi-tenant production sandbox.

### 5. `PathMaster-Pro`
- **Verified URL:** https://github.com/Vinyaaggarwal/PathMaster-Pro
- **Project Purpose:** Cross-platform graph routing and navigation system across three separate implementations.
- **Actual Tech Stack:** C++17 (CMake), JavaScript (HTML5 Canvas), Python 3.
- **Implemented Features:**
  - **C++17 Routing Engine (`RoutingEngine/`):** Dijkstra, A*, Bidirectional A* (Haversine heuristic), LRU cache (`lru_cache.h`), reverse adjacency, and an OpenStreetMap (`.osm`) subset parser.
  - **Web Visualizer (`index.html`, `js/`):** HTML5 Canvas interactive visualization of Dijkstra, A*, BFS, and DFS with traffic simulation and roadblocks on USA, Europe, and India city datasets.
  - **Python Terminal Tool (`terminal_pathfinder.py`):** CLI pathfinding utility.

### 6. `Voice_Track` (Product Name: **ScamSaathi**)
- **Verified URL:** https://github.com/Vinyaaggarwal/Voice_Track (Live: https://voice-track.vercel.app)
- **Project Purpose:** Multilingual (`hi-IN`, `en-IN`) voice-enabled AI digital safety and scam awareness assistant.
- **Actual Tech Stack:** React 18, Vite, FastAPI, OpenAI / Groq Whisper API (with demo transcript fallback), LLM scam analysis, Pytest, Node test runner.
- **Implemented Features:**
  - Voice transcription (`whisper_service.py`) and browser speech controls.
  - Scam message analysis (`routes/analyze.py`) with deterministic safety validation (`safety.py`) that redacts OTPs/PINs/card numbers and blocks unsafe advice.
  - Interactive scam drills (`digital_arrest`, `fake_courier`, `fake_kyc` in `backend/content/scenarios/`).
  - Emergency cyber-fraud guidance (`routes/recovery.py`, 1930 helpline).
- **Accuracy Caveat:** Provides awareness, risk signals, and safety guidance; does not guarantee fraud detection or financial recovery.

### 7. `Skill-Bridge`
- **Verified URL:** https://github.com/Vinyaaggarwal/Skill-Bridge
- **Project Purpose:** MERN-stack platform connecting NGOs and volunteers.
- **Actual Tech Stack:** MongoDB (Mongoose), Express.js, React 18, Vite, Tailwind CSS, Node.js, Socket.IO, JWT, bcrypt.
- **Implemented Features:** Role-based authentication (NGO vs Volunteer), opportunity CRUD, volunteer application workflow, role-specific dashboards, and real-time Socket.IO messaging & notifications.

### 8. `Perry`
- **Verified URL:** https://github.com/Vinyaaggarwal/Perry
- **Project Purpose:** AI-powered student wellness, focus, and productivity assistant ("virtual parent").
- **Actual Tech Stack:** Python, Streamlit, HuggingFace `transformers` (RoBERTa), PyTorch, TensorFlow/Keras, OpenCV (`cv2`), Plotly, Pandas.
- **Implemented Features:** Multi-label text emotion detection (28 emotions via RoBERTa), facial emotion recognition (OpenCV + TensorFlow/Keras), empathetic chatbot (`TalkToPerry.py`), Pomodoro focus timer, adaptive website blocker (`website_blocker.py`), schedule manager, and local file storage (JSON/CSV/pickle).
- **Accuracy Caveat:** Designed for student productivity and self-reflection; makes no clinical or medical efficacy claims.

### 9. `price-tracker`
- **Verified URL:** https://github.com/Vinyaaggarwal/price-tracker
- **Project Purpose:** Full-stack product price and stock monitoring application (INE Software Engineer Intern Assignment).
- **Actual Tech Stack:** Node.js, Express 5, Playwright, Supabase (`@supabase/supabase-js`), React 19, Vite.
- **Implemented Features:** Playwright product scraper (`productScraper.js`), price & stock history tracking, scrape log store (`logStore.js`), Supabase SQL schema (`schema.sql`), Express API, and React dashboard.

### 10. `urja-meter-api`
- **Verified URL:** https://github.com/Vinyaaggarwal/urja-meter-api
- **Project Purpose:** REST API wrapper and reverse-engineered integration layer for the Urja Meter Operations smart-meter portal, paired with a React/TypeScript explorer UI.
- **Actual Tech Stack:** Node.js, JavaScript, HMAC signing (`src/utils/hmac.js`), OpenAPI 3 (`openapi.json`), React 18, TypeScript, Tailwind CSS, Recharts, Node test runner (21 unit/integration tests).
- **Implemented Features:** Portal authentication (`portalClient.js`), meter search/details, consumption history with IST-to-UTC normalization and rollover/gap detection, network hierarchy, distribution transformers, and signed export proxy.

### 11. `real-time-object-tracking-opencv`
- **Verified URL:** https://github.com/Vinyaaggarwal/real-time-object-tracking-opencv
- **Project Purpose:** Real-time object detection and tracking system across webcam, video upload, and image modes.
- **Actual Tech Stack:** Python, Ultralytics YOLOv8, ByteTrack, OpenCV (`opencv-python-headless`), Streamlit, Pandas, NumPy.
- **Implemented Features:** Multi-source input (webcam, MP4/AVI/MOV, JPG/PNG), persistent ByteTrack object IDs, 80 COCO class filtering, confidence threshold controls.

### 12. `personalized-news-recommendation`
- **Verified URL:** https://github.com/Vinyaaggarwal/personalized-news-recommendation
- **Project Purpose:** NLP-based personalized news recommendation system with explainable similarity matching.
- **Actual Tech Stack:** Python, Scikit-learn (TF-IDF + cosine similarity), NLTK, Pandas, Plotly, WordCloud, Streamlit.
- **Implemented Features:** Text preprocessing (`preprocess.py`), TF-IDF vectorization & cosine similarity (`recommender.py`), Netflix-style multi-topic feed, match percentage badges, and topic checklists.

### 13. `vera`
- **Verified URL:** https://github.com/Vinyaaggarwal/vera
- **Project Purpose:** Deterministic Merchant Growth Message Engine (magicpin AI Challenge entry; reported 42/50 judge score and 41/41 unit tests).
- **Actual Tech Stack:** Python 3.11+, FastAPI, Pydantic v2, `httpx`, Pytest.
- **Implemented Features:** Pure-Python 7-stage deterministic message composition pipeline (`compose.py`), table-driven category configs for dentists, salons, restaurants, gyms, and pharmacies (`categories.py`), regex/keyword intent classifier (`intent.py`), thread-safe in-memory store with version idempotency (`store.py`), and auto-reply/hostile opt-out handling.
- **Reclassification:** Reclassified from `additional-packages` to **`backend-services`** (deterministic HTTP decision engine).

### 14. `Altern`
- **Verified URL:** https://github.com/Vinyaaggarwal/Altern
- **Project Purpose:** Standalone self-hosted AI code translator (C++, Java, Python, JS, TS) and WebSocket execution playground (subsequently unified into `Live-Syntax`).
- **Actual Tech Stack:** Python, FastAPI, WebSockets, PyTorch, Transformers (`deepseek-coder-1.3b-instruct`), PEFT (LoRA training script), HTML/JS.
- **Implemented Features:** AST/rule-based structural translation (`engine_v2.py`), local LLM translation + LoRA fine-tuning pipeline (`train_lora.py`), and WebSocket live terminal execution (`server.py`).
- **Reclassification:** Reclassified from `additional-packages` to **`developer-tools`**.

### 15. `redrob-ranker-`
- **Verified URL:** https://github.com/Vinyaaggarwal/redrob-ranker-
- **Project Purpose:** Recruiter-centric AI candidate ranking engine (Redrob Series A Founding Team AI Engineer challenge).
- **Actual Tech Stack:** Python, PyTorch, SentenceTransformers (`all-MiniLM-L6-v2`), NumPy, Streamlit, Pydantic, PyYAML, `xhtml2pdf`.
- **Implemented Features:** 4-rule deterministic honeypot/trap candidate filter, two-stage coarse-to-fine retrieval (cosine similarity on precomputed float16 embeddings for Top-2000 + multi-dimensional scoring for skills, experience, projects, stability, and behavioral signals), deterministic tie-breaking, Streamlit UI, and automated CSV/XLSX submission export.
- **Reclassification:** Reclassified from `additional-packages` to **`machine-learning-labs`**.

### 16. `spend-scope-ai`
- **Verified URL:** https://github.com/Vinyaaggarwal/spend-scope-ai
- **Project Purpose:** Early-stage web frontend prototype for auditing team AI tool subscriptions and spend (Cursor, GitHub Copilot, Claude, ChatGPT, APIs).
- **Actual Tech Stack:** TypeScript, Next.js 16, React 19, Tailwind CSS v4.
- **Implemented Features:** Responsive landing page and interactive AI-tool spend form (`app/page.tsx`) with `localStorage` persistence. Audit generation logic is currently stubbed (`"Audit generation coming next"`).
- **Documentation Inconsistencies:** Root `README.md` is the unmodified `create-next-app` boilerplate.
- **Reclassification:** Reclassified from `additional-packages` to **`developer-tools`** (early-stage web UI prototype).

### 17. `Podcaster_crew`
- **Verified URL:** https://github.com/Vinyaaggarwal/Podcaster_crew
- **Project Purpose:** Empty / uninitialized repository (0 commits, 0 source files).
- **Actual Tech Stack:** None verified.
- **Implemented Features:** None present in the repository at the time of audit.
- **Recommended Placement:** Keep in `additional-packages` clearly marked as an empty/uninitialized repository; do **not** claim Agentic AI or TTS features.

### 18. `Portfolio`
- **Verified URL:** https://github.com/Vinyaaggarwal/Portfolio (Live: https://portfolio-ten-sigma-2x2lxzzx2r.vercel.app/)
- **Project Purpose:** Personal developer portfolio website.
- **Actual Tech Stack:** React 19, Vite 8, Tailwind CSS v4, Framer Motion, Lenis, Matter.js.
- **Documentation Inconsistencies:** Root `README.md` is the default Vite + React template.
- **Recommended Placement:** `personal/` in file explorer and `portfolio.exe` in the VinyaOS bottom dock.
