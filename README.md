<div align="center">
  <img src="assets/desktop/status-bar.svg" alt="VinyaOS v1.0.0 Developer Edition Status Bar" width="100%" />
</div>

<br />

<div align="center">
  <img src="assets/terminal/boot-animation.svg" alt="VinyaOS v1.0.0 Developer Edition Boot Sequence" width="100%" />
</div>

---

## Command Palette (`Ctrl+K`)

| Command | Target | Description |
|---|---|---|
| `whoami` | [About Me](#whoami) | Identity, education & engineering focus |
| `neofetch` | [System Information](#neofetch) | VinyaOS environment & repository count |
| `ls applications` | [Desktop Applications](#ls-applications) | 9 featured engineering systems |
| `tree projects` | [File Explorer](#tree-projects) | Complete 18-repository directory tree |
| `pkg list` | [Installed Packages](#pkg-list) | Technical stack & verified modules |
| `cat milestones` | [Professional Milestones](#cat-milestones) | Internships, selections & certifications |
| `git log` | [System Monitor](#git-log) | Live GitHub telemetry & activity |
| `launch portfolio.exe` | [Live Portfolio](https://portfolio-ten-sigma-2x2lxzzx2r.vercel.app/) | External React + Tailwind portfolio |
| `connect` | [Network Manager & Dock](#connect) | Verified links & application dock |

---

<a id="whoami"></a>
## `> whoami`

**Vinya Aggarwal** — B.Tech Computer Science and Engineering, **Jaypee Institute of Information Technology, Noida** (Batch of **2027**).

> **Engineering beyond the interface.**  
> Building the logic, intelligence and infrastructure behind meaningful applications.

**Core Engineering Interests:** Software Engineering · Backend Engineering · Algorithms and Systems · Applied AI and Machine Learning · Autonomous AI Agents · Developer Tools · Full-stack Development

---

<a id="neofetch"></a>
## `> neofetch`

<div align="center">
  <img src="assets/generated/neofetch-panel.svg" alt="VinyaOS Neofetch System Information Panel" width="100%" />
</div>

---

<a id="ls-applications"></a>
## `> ls applications` — Desktop Environment

Click any application card to open its source repository.

<div align="center">
<table>
  <tr>
    <td align="center" width="33%">
      <a href="https://github.com/Vinyaaggarwal/Tomato-Live">
        <img src="assets/applications/tomatolive.svg" alt="tomatolive.service — Tomato Live" width="100%" />
      </a>
    </td>
    <td align="center" width="33%">
      <a href="https://github.com/Vinyaaggarwal/autonomous-3d-navigation-agent">
        <img src="assets/applications/navigator3d.svg" alt="navigator3d.agent — Autonomous 3D Navigation Agent" width="100%" />
      </a>
    </td>
    <td align="center" width="33%">
      <a href="https://github.com/Vinyaaggarwal/InternX">
        <img src="assets/applications/internx.svg" alt="internx.service — InternX" width="100%" />
      </a>
    </td>
  </tr>
  <tr>
    <td align="center" width="33%">
      <a href="https://github.com/Vinyaaggarwal/Live-Syntax">
        <img src="assets/applications/livesyntax.svg" alt="livesyntax.exe — Live Syntax" width="100%" />
      </a>
    </td>
    <td align="center" width="33%">
      <a href="https://github.com/Vinyaaggarwal/PathMaster-Pro">
        <img src="assets/applications/pathmaster.svg" alt="pathmaster.exe — PathMaster Pro" width="100%" />
      </a>
    </td>
    <td align="center" width="33%">
      <a href="https://github.com/Vinyaaggarwal/Voice_Track">
        <img src="assets/applications/scamsaathi.svg" alt="scamsaathi.ai — ScamSaathi" width="100%" />
      </a>
    </td>
  </tr>
  <tr>
    <td align="center" width="33%">
      <a href="https://github.com/Vinyaaggarwal/Skill-Bridge">
        <img src="assets/applications/skillbridge.svg" alt="skillbridge.app — SkillBridge" width="100%" />
      </a>
    </td>
    <td align="center" width="33%">
      <a href="https://github.com/Vinyaaggarwal/Perry">
        <img src="assets/applications/perry.svg" alt="perry.ai — PERRY" width="100%" />
      </a>
    </td>
    <td align="center" width="33%">
      <a href="https://github.com/Vinyaaggarwal/price-tracker">
        <img src="assets/applications/pricetracker.svg" alt="pricetracker.service — Price Tracker" width="100%" />
      </a>
    </td>
  </tr>
</table>
</div>

### Application Specifications

<details>
<summary><strong>Inspect verified architecture &amp; implementation details for all 9 desktop applications</strong></summary>

1. **[`tomatolive.service`](https://github.com/Vinyaaggarwal/Tomato-Live)** *(Backend Infrastructure)*  
   Real-time food delivery and dispatch backend built with FastAPI, PostgreSQL 16 (SQLAlchemy async + Alembic), Redis 7 (Streams, GEO, Pub/Sub), and React/TypeScript portals. Implements order state machines with idempotency keys, HMAC payment webhooks, transactional outbox publishing to `stream:dispatch`, `WITH FOR UPDATE` concurrency locks preventing duplicate rider assignment, rider capacity & 30s offer expiration, live GPS tracking with approximate ETA over SSE, and an LLM tool-calling support agent.

2. **[`navigator3d.agent`](https://github.com/Vinyaaggarwal/autonomous-3d-navigation-agent)** *(Autonomous Intelligence)*  
   LLM-orchestrated 3D drone navigation agent separating LLM tool-calling (`agent/`) from deterministic planning tools (`tools/`). Supports natural-language constraint parsing with persistent `--session` state, analytical segment-to-AABB intersection/distance, 3D visibility graph + Dijkstra, clearance-weighted 3D grid A*, directional detours, bidirectional distinctness checks, cell-decomposition infeasibility proof, and route ranking. Automated pytest suite runs offline using `StubLLMClient` (live OpenAI/Ollama execution requires external runtime).

3. **[`internx.service`](https://github.com/Vinyaaggarwal/InternX)** *(Backend and Applied AI)*  
   Career intelligence platform built with FastAPI, React/Vite, Docker Compose, and **MongoDB** (`motor` async driver + `pymongo` — note: the repository description mentions PostgreSQL, while the codebase and Docker Compose implement MongoDB). Includes JWT + RBAC auth, an ATS resume scoring microservice (`ats_scorer/` with SentenceTransformers & spaCy), RAG/LLM bio generation, LinUCB contextual bandit job recommendations, PyTorch applicant ranking, and external job retrieval.

4. **[`livesyntax.exe`](https://github.com/Vinyaaggarwal/Live-Syntax)** *(Developer Tools)*  
   Collaborative cloud IDE (React, CodeMirror, Node.js, Socket.IO, MongoDB) unified with an AI code translator and execution runner (FastAPI, WebSockets). Translates across **C++, Java, Python, JavaScript, and TypeScript** using local `deepseek-coder-1.3b-instruct` / Ollama with LRU caching and an AST/rule-based structural fallback (`engine_v2.py`), plus batch and WebSocket terminal execution with timeouts (local subprocess execution without container sandboxing).

5. **[`pathmaster.exe`](https://github.com/Vinyaaggarwal/PathMaster-Pro)** *(Algorithms and Systems)*  
   Cross-platform routing ecosystem with three separate implementations: a **C++17** CMake engine (Dijkstra, A*, Bidirectional A* with Haversine heuristic, LRU cache, OpenStreetMap `.osm` subset parser), an **HTML5 Canvas / JavaScript** visualizer (Dijkstra, A*, BFS, DFS with traffic/roadblock simulation), and a **Python** terminal pathfinder.

6. **[`scamsaathi.ai`](https://github.com/Vinyaaggarwal/Voice_Track)** *(Voice AI and Safety · [Live](https://voice-track.vercel.app))*  
   Multilingual (`hi-IN` and `en-IN`) voice-enabled digital safety assistant built with React and FastAPI. Features OpenAI/Groq Whisper transcription (with demo fallback), LLM scam analysis paired with deterministic safety validation (`safety.py` redacting OTP/PIN/card digits and blocking unsafe advice), interactive scam drills (`digital_arrest`, `fake_courier`, `fake_kyc`), and 1930 cyber-fraud guidance. Designed for awareness and risk signals, not guaranteed fraud detection or recovery.

7. **[`skillbridge.app`](https://github.com/Vinyaaggarwal/Skill-Bridge)** *(Full-stack and Real-time Systems)*  
   MERN-stack platform connecting NGOs and volunteers with JWT + bcrypt role-based authentication, opportunity CRUD, volunteer application workflows, role-specific dashboards, and real-time Socket.IO messaging backed by Mongoose models.

8. **[`perry.ai`](https://github.com/Vinyaaggarwal/Perry)** *(Applied AI)*  
   Local-first student productivity and wellness hub built with Python and Streamlit. Combines RoBERTa multi-label text emotion detection, OpenCV + TensorFlow/Keras facial emotion recognition, an empathetic chatbot, Pomodoro focus timer, adaptive website blocking, and local storage. Intended for productivity and self-reflection, not clinical or medical use.

9. **[`pricetracker.service`](https://github.com/Vinyaaggarwal/price-tracker)** *(Automation and Data Engineering)*  
   Full-stack product price and stock monitor built with Node.js/Express 5, Playwright scraping, Supabase persistence (`schema.sql`), scrape log tracking, and a React/Vite dashboard.

</details>

---

### Secondary Applications & Utilities

| Package | Category | Stack | Summary |
|---|---|---|---|
| [`urja-meter-api`](https://github.com/Vinyaaggarwal/urja-meter-api) | API Integration | Node.js, HMAC, OpenAPI 3, React, TypeScript | REST API wrapper for the Urja Meter Ops smart-meter portal with IST-to-UTC normalization, transformer hierarchy, signed exports, and 21 tests. |
| [`real-time-object-tracking-opencv`](https://github.com/Vinyaaggarwal/real-time-object-tracking-opencv) | Computer Vision | Python, YOLOv8, ByteTrack, OpenCV, Streamlit | Multi-mode (webcam, video, image) object detection and persistent-ID tracking across 80 COCO classes. |
| [`personalized-news-recommendation`](https://github.com/Vinyaaggarwal/personalized-news-recommendation) | Machine Learning | Python, Scikit-learn, TF-IDF, NLTK, Streamlit | NLP news recommender using TF-IDF vectorization and cosine similarity with explainable match badges. |
| [`vera`](https://github.com/Vinyaaggarwal/vera) | Deterministic Decision Engine | Python 3.11+, FastAPI, Pydantic v2, Pytest | Deterministic merchant growth message engine (magicpin AI Challenge; 42/50 judge score, 41/41 tests) using a 7-stage rule pipeline. |
| [`Altern`](https://github.com/Vinyaaggarwal/Altern) | Developer Tools | Python, FastAPI, WebSockets, PyTorch, DeepSeek-Coder | Self-hosted AI code translator (C++, Java, Python, JS, TS) with AST fallback, LoRA fine-tuning, and WebSocket terminal. |
| [`redrob-ranker-`](https://github.com/Vinyaaggarwal/redrob-ranker-) | Machine Learning | Python, PyTorch, SentenceTransformers, Streamlit | Two-stage candidate ranking engine using `all-MiniLM-L6-v2` embeddings, 4-rule honeypot filtering, and multi-dimensional scoring. |
| [`spend-scope-ai`](https://github.com/Vinyaaggarwal/spend-scope-ai) | Web Prototype | TypeScript, Next.js 16, React 19, Tailwind CSS v4 | Early-stage frontend prototype for auditing team AI tool subscriptions with `localStorage` persistence. |
| [`Podcaster_crew`](https://github.com/Vinyaaggarwal/Podcaster_crew) | Uninitialized | None | Empty public repository (0 commits, 0 files at time of audit). |
| [`Portfolio`](https://github.com/Vinyaaggarwal/Portfolio) | Personal Website | React 19, Vite 8, Tailwind CSS v4, Framer Motion | Personal portfolio website ([live](https://portfolio-ten-sigma-2x2lxzzx2r.vercel.app/)) represented as `portfolio.exe` in the dock. |

---

### Contribution Activity

<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/generated/github-contribution-grid-snake-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="assets/generated/github-contribution-grid-snake.svg" />
    <img alt="GitHub Contribution Visualization" src="assets/generated/github-contribution-grid-snake-dark.svg" width="100%" />
  </picture>
</div>

---

<a id="tree-projects"></a>
## `> tree projects` — File Explorer

All **18 original public repositories** (reclassified from source inspection; excluding private `Expense-tracker`, forked `forage-midas`, and this profile repo):

```text
/home/vinya/projects/
├── backend-services/
│   ├── Tomato-Live                  -> Real-time food delivery & dispatch backend
│   ├── InternX                      -> AI career intelligence & ATS platform
│   ├── Skill-Bridge                 -> MERN NGO-volunteer platform with Socket.IO
│   ├── urja-meter-api               -> Smart-meter portal REST API & OpenAPI docs
│   └── vera                         -> Deterministic merchant growth message engine
├── autonomous-intelligence/
│   ├── autonomous-3d-navigation-agent -> LLM-orchestrated 3D drone path planner
│   └── Voice_Track                  -> ScamSaathi multilingual voice safety assistant
├── developer-tools/
│   ├── Live-Syntax                  -> Collaborative cloud IDE + AI code translator
│   ├── Altern                       -> Standalone AI code translator & WebSocket runner
│   └── spend-scope-ai               -> Next.js AI spend audit UI prototype
├── algorithms-and-systems/
│   └── PathMaster-Pro               -> C++17 routing engine, Canvas visualizer & CLI
├── machine-learning-labs/
│   ├── Perry                        -> Student wellness & emotion recognition hub
│   ├── real-time-object-tracking-opencv -> YOLOv8 + ByteTrack real-time tracker
│   ├── personalized-news-recommendation -> TF-IDF & cosine similarity recommender
│   └── redrob-ranker-               -> Semantic candidate retrieval & ranking engine
├── automation/
│   └── price-tracker                -> Playwright price monitor & Supabase store
├── additional-packages/
│   └── Podcaster_crew               -> Empty / uninitialized repository
└── personal/
    └── Portfolio                    -> React + Tailwind personal portfolio
```

<details>
<summary><strong>Clickable repository index (all 18 original public repositories)</strong></summary>

- **backend-services:** [Tomato-Live](https://github.com/Vinyaaggarwal/Tomato-Live) · [InternX](https://github.com/Vinyaaggarwal/InternX) · [Skill-Bridge](https://github.com/Vinyaaggarwal/Skill-Bridge) · [urja-meter-api](https://github.com/Vinyaaggarwal/urja-meter-api) · [vera](https://github.com/Vinyaaggarwal/vera)
- **autonomous-intelligence:** [autonomous-3d-navigation-agent](https://github.com/Vinyaaggarwal/autonomous-3d-navigation-agent) · [Voice_Track](https://github.com/Vinyaaggarwal/Voice_Track)
- **developer-tools:** [Live-Syntax](https://github.com/Vinyaaggarwal/Live-Syntax) · [Altern](https://github.com/Vinyaaggarwal/Altern) · [spend-scope-ai](https://github.com/Vinyaaggarwal/spend-scope-ai)
- **algorithms-and-systems:** [PathMaster-Pro](https://github.com/Vinyaaggarwal/PathMaster-Pro)
- **machine-learning-labs:** [Perry](https://github.com/Vinyaaggarwal/Perry) · [real-time-object-tracking-opencv](https://github.com/Vinyaaggarwal/real-time-object-tracking-opencv) · [personalized-news-recommendation](https://github.com/Vinyaaggarwal/personalized-news-recommendation) · [redrob-ranker-](https://github.com/Vinyaaggarwal/redrob-ranker-)
- **automation:** [price-tracker](https://github.com/Vinyaaggarwal/price-tracker)
- **additional-packages:** [Podcaster_crew](https://github.com/Vinyaaggarwal/Podcaster_crew)
- **personal:** [Portfolio](https://github.com/Vinyaaggarwal/Portfolio)

</details>

---

<a id="pkg-list"></a>
## `> pkg list` — Installed Packages

| OS Module | Established Stack | Project-Specific Exposure |
|---|---|---|
| **Core Runtime** | C++, Python, JavaScript, TypeScript | — |
| **Backend Engine** | FastAPI, Node.js, Express.js, REST APIs, WebSockets, JWT, RBAC | Socket.IO, SSE, HMAC signing, OpenAPI 3 |
| **Frontend Interface** | React, Vite, Tailwind CSS, HTML, CSS, Streamlit | Next.js, CodeMirror, Leaflet, Recharts |
| **Database Engine** | MongoDB, PostgreSQL | Redis (Streams/GEO), Supabase, SQLAlchemy, Alembic |
| **Intelligence Engine** | PyTorch, TensorFlow, Scikit-learn, Transformers, RAG, LLM integrations, Autonomous Agents | SentenceTransformers, LinUCB Bandits, PEFT/LoRA, RoBERTa |
| **Computer Vision** | OpenCV, YOLO (YOLOv8), ByteTrack | — |
| **Algorithm Engine** | Graph algorithms (Dijkstra, A*, Bidirectional A*, BFS, DFS), LRU caching, Priority queues, Computational geometry (3D AABB, visibility graphs), Data structures | OpenStreetMap parsing |
| **Automation** | Playwright, Scheduled tasks (GitHub Actions, background workers) | APScheduler |
| **Infrastructure** | Docker, Docker Compose, Git, GitHub, Linux | Nginx, Vercel |

---

<a id="cat-milestones"></a>
## `> cat /var/log/milestones`

| Type | Milestone | Status |
|---|---|---|
| **Internship** | AI Intern — Codec Technologies | Completed |
| **Selection** | Selected for Amazon ML Summer School 2026 | Selected |
| **Selection** | Selected for Infosys Springboard Virtual Internship 6.0 | Selected |
| **Certification** | Oracle Cloud Infrastructure 2025 Certified Generative AI Professional | Certified |
| **Project Milestone** | Personalized News Recommendation System | Built & Documented |
| **Project Milestone** | Real-Time Object Tracking System | Built & Documented |
| **Education** | B.Tech CSE, Jaypee Institute of Information Technology (JIIT Noida) — Batch 2027 | Ongoing |

---

<a id="git-log"></a>
## `> git log` — System Monitor

<div align="center">
  <img src="assets/generated/system-monitor.svg" alt="VinyaOS System Monitor Dashboard" width="100%" />
</div>

---

<a id="connect"></a>
## Network Manager & Application Dock

<div align="center">
<table>
  <tr>
    <td align="center">
      <a href="https://github.com/Vinyaaggarwal">
        <img src="assets/desktop/dock-github.svg" alt="GitHub Profile (@Vinyaaggarwal)" />
      </a>
    </td>
    <td align="center">
      <a href="#tree-projects">
        <img src="assets/desktop/dock-explorer.svg" alt="Repository Explorer (18 projects)" />
      </a>
    </td>
    <td align="center">
      <a href="https://portfolio-ten-sigma-2x2lxzzx2r.vercel.app/">
        <img src="assets/desktop/dock-portfolio.svg" alt="Launch portfolio.exe" />
      </a>
    </td>
  </tr>
</table>
</div>
