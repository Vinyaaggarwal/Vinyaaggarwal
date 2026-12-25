# VinyaOS — Setup, Automation & Limitations (`SETUP.md`)

## Architecture Overview

- `config.json` — Centralized profile metadata, VinyaOS color palette, exclusions (`Expense-tracker`, `forage-midas`, `Vinyaaggarwal`), and featured/secondary application catalog.
- `PROJECT_AUDIT.md` — Ground-truth inspection report of all 18 original public repositories.
- `scripts/discover_repositories.py` — Loads `config.json` and filters out private, forked, and profile repositories.
- `scripts/fetch_github_data.py` — Fetches public GitHub API telemetry (`/users/{user}`, `/users/{user}/repos`, `/users/{user}/events/public`) with rate-limit handling and fallback preservation.
- `scripts/generate_assets.py` — Generates `assets/generated/neofetch-panel.svg` and `assets/generated/system-monitor.svg` with XML escaping.
- `scripts/validate_assets.py` — Validates XML well-formedness, `viewBox`/`aria-label` attributes, absence of `<script>` tags, and all relative links in `README.md`.
- `.github/workflows/update-profile.yml` — Daily (`03:00 UTC`) and manual (`workflow_dispatch`) telemetry refresh using `GITHUB_TOKEN` (`contents: write`) and `[skip ci]` loop prevention.
- `.github/workflows/contribution-visualization.yml` — Daily (`04:00 UTC`) and manual contribution snake generation via `Platane/snk@v3`.

## Local Execution

```bash
python scripts/fetch_github_data.py
python scripts/generate_assets.py
python scripts/validate_assets.py
pytest -v
```

## GitHub Actions Deployment

1. Push the repository to `https://github.com/Vinyaaggarwal/Vinyaaggarwal`.
2. In **Settings → Actions → General**, ensure **Workflow permissions** allow **Read and write permissions** (or rely on the workflow-level `permissions: contents: write`).
3. Trigger **Update VinyaOS Profile Telemetry** and **Generate Contribution Snake** manually once from the **Actions** tab to generate the initial live contribution snake SVGs.

## Known Limitations (GitHub Markdown Sandbox)

- GitHub README rendering strips arbitrary JavaScript, React, iframes, and external CSS.
- All interactive-looking terminal, desktop, and monitor panels are static or SVG-native visual components wrapped in standard Markdown/HTML anchor links.
- The contribution snake placeholder SVGs are replaced by `Platane/snk@v3` on the first GitHub Actions run.
