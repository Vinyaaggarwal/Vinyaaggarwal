<div align="center">
  <img src="assets/desktop/status-bar.svg" alt="VinyaOS v2.0 Unified Desktop Edition Status Bar" width="100%" />
</div>

<br />

<div align="center">
  <img src="assets/terminal/boot-animation.svg" alt="VinyaOS v2.0 Unified Desktop Edition Boot Sequence" width="100%" />
</div>

<br />

<!-- OS Navigation Toolbar -->
<div align="center">
  <a href="#about"><img src="assets/desktop/nav-about.svg" alt="About" /></a>
  <a href="#applications"><img src="assets/desktop/nav-apps.svg" alt="Applications" /></a>
  <a href="#architecture"><img src="assets/desktop/nav-arch.svg" alt="Architecture" /></a>
  <a href="#system-information"><img src="assets/desktop/nav-sysinfo.svg" alt="System Information" /></a>
  <a href="#packages"><img src="assets/desktop/nav-packages.svg" alt="Packages" /></a>
  <a href="#milestones"><img src="assets/desktop/nav-milestones.svg" alt="Milestones" /></a>
  <a href="#monitor"><img src="assets/desktop/nav-monitor.svg" alt="Monitor" /></a>
  <a href="#file-explorer"><img src="assets/desktop/nav-explorer.svg" alt="File Explorer" /></a>
  <a href="#contact"><img src="assets/desktop/nav-contact.svg" alt="Contact" /></a>
</div>

---

<a id="about"></a>
### `vinya@os:~$ whoami`

**Vinya Aggarwal** — **B.Tech Computer Science and Engineering**, Jaypee Institute of Information Technology, Noida *(Expected 2027)*  
**Engineering beyond the interface.** Building the logic, intelligence and infrastructure behind meaningful applications across **Backend Systems**, **Applied AI & Autonomous Agents**, **Algorithms**, and **Developer Tools**.  
**Quick Links:** [Live Portfolio (`portfolio.exe`)](https://portfolio-ten-sigma-2x2lxzzx2r.vercel.app/) · [LinkedIn](https://www.linkedin.com/in/vinya-aggarwal/) · [Resume (`resume.pdf`)](https://drive.google.com/file/d/1jj7-Rtov_EMAO9ZwzTIn7Mi3oKGcXeQm/view?usp=sharing) · [GitHub (`@Vinyaaggarwal`)](https://github.com/Vinyaaggarwal)

---

<a id="applications"></a>
## Desktop Environment — Featured Applications

Click any application window to inspect its source repository.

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
      <a href="https://github.com/Vinyaaggarwal/vera">
        <img src="assets/applications/vera.svg" alt="vera.service — VERA" width="100%" />
      </a>
    </td>
    <td align="center" width="33%">
      <a href="https://github.com/Vinyaaggarwal/Perry">
        <img src="assets/applications/perry.svg" alt="perry.ai — PERRY" width="100%" />
      </a>
    </td>
  </tr>
</table>
</div>

<details>
<summary><strong>Detailed Application Specifications (9 Featured Systems)</strong></summary>

1. **[`tomatolive.service`](https://github.com/Vinyaaggarwal/Tomato-Live)** *(Backend Infrastructure)*  
   Real-time food delivery and dispatch backend built with FastAPI, PostgreSQL 16 (SQLAlchemy async + Alembic), Redis 7 (Streams, GEO, Pub/Sub), and React/TypeScript portals. Implements order state machines with idempotency keys, HMAC payment webhooks, transactional outbox publishing to `stream:dispatch`, `WITH FOR UPDATE` concurrency locks preventing duplicate rider assignment, rider capacity & 30s offer expiration, live GPS tracking with approximate ETA over SSE, and an LLM tool-calling support agent.

2. **[`navigator3d.agent`](https://github.com/Vinyaaggarwal/autonomous-3d-navigation-agent)** *(Autonomous Intelligence)*  
   LLM-orchestrated 3D drone navigation agent separating LLM tool-calling (`agent/`) from deterministic planning tools (`tools/`). Supports natural-language constraint parsing with persistent `--session` state, analytical segment-to-AABB intersection/distance, 3D visibility graph + Dijkstra, clearance-weighted 3D grid A*, directional detours, bidirectional distinctness checks, cell-decomposition infeasibility proof, and route ranking. Automated pytest suite runs offline using `StubLLMClient` (live OpenAI/Ollama execution requires external runtime).

3. **[`internx.service`](https://github.com/Vinyaaggarwal/InternX)** *(Backend and Applied AI)*  
   Career intelligence platform built with FastAPI, React/Vite, Docker Compose, and **MongoDB** (`motor` async driver + `pymongo` — resolving the PostgreSQL mention in the GitHub repo description). Includes JWT + RBAC auth, an ATS resume scoring microservice (`ats_scorer/` with SentenceTransformers & spaCy), RAG/LLM bio generation, LinUCB contextual bandit job recommendations, PyTorch applicant ranking, and external job retrieval.

4. **[`livesyntax.exe`](https://github.com/Vinyaaggarwal/Live-Syntax)** *(Developer Tools)*  
   Collaborative cloud IDE (React, CodeMirror, Node.js, Socket.IO, MongoDB) unified with an AI code translator and execution runner (FastAPI, WebSockets). Translates across **C++, Java, Python, JavaScript, and TypeScript** using local `deepseek-coder-1.3b-instruct` / Ollama with LRU caching and an AST/rule-based structural fallback (`engine_v2.py`), plus batch and WebSocket terminal execution with timeouts (local subprocess execution without container sandboxing).

5. **[`pathmaster.exe`](https://github.com/Vinyaaggarwal/PathMaster-Pro)** *(Algorithms and Systems)*  
   Cross-platform routing ecosystem with three separate implementations: a **C++17** CMake engine (Dijkstra, A*, Bidirectional A* with Haversine heuristic, LRU cache, OpenStreetMap `.osm` subset parser), an **HTML5 Canvas / JavaScript** visualizer (Dijkstra, A*, BFS, DFS with traffic/roadblock simulation), and a **Python** terminal pathfinder.

6. **[`scamsaathi.ai`](https://github.com/Vinyaaggarwal/Voice_Track)** *(Voice AI and Safety · [Live](https://voice-track.vercel.app))*  
   Multilingual (`hi-IN` and `en-IN`) voice-enabled digital safety assistant built with React and FastAPI. Features OpenAI/Groq Whisper transcription (with demo fallback), LLM scam analysis paired with deterministic safety validation (`safety.py` redacting OTP/PIN/card digits and blocking unsafe advice), interactive scam drills (`digital_arrest`, `fake_courier`, `fake_kyc`), and 1930 cyber-fraud guidance. Designed for awareness and risk signals, not guaranteed fraud detection or recovery.

7. **[`skillbridge.app`](https://github.com/Vinyaaggarwal/Skill-Bridge)** *(Full-stack and Real-time Systems)*  
   MERN-stack platform connecting NGOs and volunteers with JWT + bcrypt role-based authentication, opportunity CRUD, volunteer application workflows, role-specific dashboards, and real-time Socket.IO messaging backed by Mongoose models.

8. **[`vera.service`](https://github.com/Vinyaaggarwal/vera)** *(Deterministic Decision Engine)*  
   Deterministic merchant growth message engine (magicpin AI Challenge; 42/50 judge score, 41/41 unit tests). Built with Python 3.11+, FastAPI, and Pydantic v2 using a 7-stage pure-Python composition pipeline, table-driven category configs, regex/keyword intent routing, and a thread-safe version-idempotent store.

9. **[`perry.ai`](https://github.com/Vinyaaggarwal/Perry)** *(Applied AI)*  
   Local-first student productivity and wellness hub built with Python and Streamlit. Combines RoBERTa multi-label text emotion detection, OpenCV + TensorFlow/Keras facial emotion recognition, an empathetic chatbot, Pomodoro focus timer, adaptive website blocking, and local storage. Intended for productivity and self-reflection, not clinical or medical use.

</details>

<details>
<summary><strong>Additional Applications &amp; Utilities (Price Tracker, Urja Meter API, Altern, Redrob Ranker &amp; more)</strong></summary>

- **[`price-tracker`](https://github.com/Vinyaaggarwal/price-tracker)** *(Automation & Data Engineering)* — Full-stack product price and stock monitor using Playwright scraping, Node.js/Express 5 APIs, Supabase persistence (`schema.sql`), scrape logs, and a React 19 + Vite dashboard.
- **[`urja-meter-api`](https://github.com/Vinyaaggarwal/urja-meter-api)** *(API Integration)* — REST API wrapper for the Urja Meter Ops smart-meter portal with HMAC signing, OpenAPI 3 docs, IST-to-UTC normalization, transformer hierarchy, React/TypeScript UI, and 21 unit/integration tests.
- **[`Altern`](https://github.com/Vinyaaggarwal/Altern)** *(Developer Tools)* — Standalone self-hosted AI code translator (`C++`, `Java`, `Python`, `JS`, `TS`) combining an AST/rule engine (`engine_v2.py`) with local `deepseek-coder-1.3b-instruct` (PyTorch/PEFT LoRA) and a WebSocket execution playground. *Difference from `Live-Syntax`:* `Altern` is the standalone translator + execution microservice, whereas `Live-Syntax` is the collaborative multi-user React/Socket.IO/MongoDB cloud IDE that later integrated `Altern`'s `model_server` and `frontend`.
- **[`redrob-ranker-`](https://github.com/Vinyaaggarwal/redrob-ranker-)** *(Applied ML / Retrieval)* — Two-stage coarse-to-fine candidate ranking engine using `all-MiniLM-L6-v2` dense embeddings, 4-rule honeypot filtering, multi-dimensional scoring, Streamlit UI, and CSV/XLSX export.
- **[`real-time-object-tracking-opencv`](https://github.com/Vinyaaggarwal/real-time-object-tracking-opencv)** *(Computer Vision)* — Multi-mode (webcam, video, image) object detection and persistent-ID tracking built with YOLOv8, ByteTrack, OpenCV, and Streamlit across 80 COCO classes.
- **[`personalized-news-recommendation`](https://github.com/Vinyaaggarwal/personalized-news-recommendation)** *(Machine Learning)* — NLP news recommender using TF-IDF vectorization, cosine similarity, NLTK preprocessing, and a Streamlit UI with explainable match badges.

</details>

---

<a id="architecture"></a>
## Engineering Architecture Topology

<div align="center">
  <img src="assets/architecture/engineering-topology.svg" alt="VinyaOS Engineering Architecture Topology" width="100%" />
</div>

### Contribution Activity

<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/generated/github-contribution-grid-snake-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="assets/generated/github-contribution-grid-snake.svg" />
    <img alt="GitHub Contribution Visualization" src="assets/generated/github-contribution-grid-snake-dark.svg" width="100%" />
  </picture>
</div>

---

<a id="system-information"></a>
## System Information (`neofetch`)

<div align="center">
  <img src="assets/generated/neofetch-panel.svg" alt="VinyaOS Neofetch System Information Panel" width="100%" />
</div>

---

<a id="packages"></a>
## VinyaOS Package Manager (`vinya-pkg`)

<div align="center">
  <img src="assets/modules/package-manager.svg" alt="VinyaOS Package Manager Modules" width="100%" />
</div>

---

<a id="milestones"></a>
## Professional Milestones (`/var/log/milestones`)

<div align="center">
  <img src="assets/terminal/milestones-timeline.svg" alt="VinyaOS Professional Milestones Timeline" width="100%" />
</div>

---

<a id="monitor"></a>
## System Monitor (`github-telemetry`)

<div align="center">
  <img src="assets/generated/system-monitor.svg" alt="VinyaOS System Monitor Dashboard" width="100%" />
</div>

---

<a id="file-explorer"></a>
## File Explorer (`/home/vinya/projects/`)

<details>
<summary><strong>Complete Repository Directory (18 Original Public Repositories)</strong></summary>

- **`backend-services/`**: [Tomato-Live](https://github.com/Vinyaaggarwal/Tomato-Live) · [InternX](https://github.com/Vinyaaggarwal/InternX) · [Skill-Bridge](https://github.com/Vinyaaggarwal/Skill-Bridge) · [urja-meter-api](https://github.com/Vinyaaggarwal/urja-meter-api) · [vera](https://github.com/Vinyaaggarwal/vera)
- **`autonomous-intelligence/`**: [autonomous-3d-navigation-agent](https://github.com/Vinyaaggarwal/autonomous-3d-navigation-agent) · [Voice_Track](https://github.com/Vinyaaggarwal/Voice_Track)
- **`developer-tools/`**: [Live-Syntax](https://github.com/Vinyaaggarwal/Live-Syntax) · [Altern](https://github.com/Vinyaaggarwal/Altern)
- **`algorithms-and-systems/`**: [PathMaster-Pro](https://github.com/Vinyaaggarwal/PathMaster-Pro)
- **`machine-learning-labs/`**: [Perry](https://github.com/Vinyaaggarwal/Perry) · [real-time-object-tracking-opencv](https://github.com/Vinyaaggarwal/real-time-object-tracking-opencv) · [personalized-news-recommendation](https://github.com/Vinyaaggarwal/personalized-news-recommendation) · [redrob-ranker-](https://github.com/Vinyaaggarwal/redrob-ranker-)
- **`automation/`**: [price-tracker](https://github.com/Vinyaaggarwal/price-tracker)
- **`personal/`**: [Portfolio](https://github.com/Vinyaaggarwal/Portfolio) ([Live Site](https://portfolio-ten-sigma-2x2lxzzx2r.vercel.app/))

</details>

<details>
<summary><strong>Research, Prototypes &amp; Uninitialized Repositories</strong></summary>

- **[`spend-scope-ai`](https://github.com/Vinyaaggarwal/spend-scope-ai)** *(Early-Stage Web Prototype)* — Next.js 16 + React 19 + Tailwind CSS v4 frontend prototype for auditing team AI tool subscriptions with `localStorage` persistence; audit generation backend is not yet implemented.
- **[`Podcaster_crew`](https://github.com/Vinyaaggarwal/Podcaster_crew)** *(Uninitialized / Empty)* — Empty public repository (0 commits, 0 source files at time of audit).

</details>

---

<a id="contact"></a>
## Network Manager & Application Dock

<div align="center">
  <a href="https://github.com/Vinyaaggarwal"><img src="assets/desktop/dock-github.svg" alt="GitHub Profile (@Vinyaaggarwal)" /></a>
  <a href="#file-explorer"><img src="assets/desktop/dock-explorer.svg" alt="Repository Explorer (18 projects)" /></a>
  <a href="https://portfolio-ten-sigma-2x2lxzzx2r.vercel.app/"><img src="assets/desktop/dock-portfolio.svg" alt="Launch portfolio.exe" /></a>
  <a href="https://www.linkedin.com/in/vinya-aggarwal/"><img src="assets/desktop/dock-linkedin.svg" alt="LinkedIn Profile (vinya-aggarwal)" /></a>
  <a href="https://drive.google.com/file/d/1jj7-Rtov_EMAO9ZwzTIn7Mi3oKGcXeQm/view?usp=sharing"><img src="assets/desktop/dock-resume.svg" alt="Resume (resume.pdf)" /></a>
</div>

<br />

<div align="center">
  <img src="assets/terminal/system-footer.svg" alt="VinyaOS System Ready Footer" width="100%" />
</div>
