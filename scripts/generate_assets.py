#!/usr/bin/env python3
"""Generate Neofetch and System Monitor SVGs from config.json and github_stats.json."""

from __future__ import annotations

import json
import sys
from html import escape
from pathlib import Path
from typing import Any

from discover_repositories import load_config


ROOT = Path(__file__).resolve().parent.parent
GENERATED_DIR = ROOT / "assets" / "generated"
STATS_PATH = GENERATED_DIR / "github_stats.json"

LANG_COLORS = {
    "Python": "#38BDF8",
    "JavaScript": "#FBBF24",
    "TypeScript": "#A78BFA",
    "C++": "#4ADE80",
    "HTML": "#FB7185",
    "CSS": "#2DD4BF",
}


def safe_text(value: Any, max_len: int = 48) -> str:
    text = str(value or "").strip()
    if len(text) > max_len:
        text = text[: max_len - 1] + "…"
    return escape(text, quote=True)


def render_neofetch_svg(config: dict[str, Any], stats: dict[str, Any]) -> str:
    os_info = config["os"]
    repo_count = stats.get("original_repo_count", 18)
    total_public = stats.get("public_repos_total", repo_count)

    rows = [
        ("OS", f"{os_info['name']} {os_info['edition']}"),
        ("Kernel", os_info["kernel"]),
        ("Distribution", os_info["distribution"]),
        ("Build", os_info["build"]),
        ("Shell", os_info["shell"]),
        ("Runtime", os_info["runtime"]),
        ("Packages", f"{repo_count} original repos ({total_public} public on GitHub)"),
        ("Location", os_info["location"]),
        ("Status", os_info["status"]),
    ]

    row_svg = []
    y = 104
    for key, val in rows:
        val_color = "#4ADE80" if key == "Status" else "#E2E8F0"
        row_svg.append(
            f'  <text x="330" y="{y}" fill="#38BDF8" class="mono" font-size="13" font-weight="700">{safe_text(key)}:</text>'
            f'<text x="448" y="{y}" fill="{val_color}" class="mono" font-size="13">{safe_text(val, 58)}</text>'
        )
        y += 24

    palette_swatches = [
        "#080D14", "#111827", "#263244", "#38BDF8",
        "#A78BFA", "#4ADE80", "#FBBF24", "#FB7185",
    ]
    swatches_svg = []
    sx = 330
    for color in palette_swatches:
        swatches_svg.append(
            f'  <rect x="{sx}" y="330" width="24" height="14" rx="3" fill="{color}" stroke="#263244" stroke-width="1"/>'
        )
        sx += 30

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1100 370" width="1100" height="370" role="img" aria-label="VinyaOS Neofetch System Information">
  <defs>
    <linearGradient id="nfV" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#38BDF8"/>
      <stop offset="100%" stop-color="#A78BFA"/>
    </linearGradient>
    <style>
      .mono {{ font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace; }}
    </style>
  </defs>

  <rect x="1" y="1" width="1098" height="368" rx="14" fill="#080D14" stroke="#263244" stroke-width="2"/>
  <path d="M1 15 C1 7 7 1 15 1 H1085 C1093 1 1099 7 1099 15 V38 H1 Z" fill="#111827"/>
  <line x1="1" y1="38" x2="1099" y2="38" stroke="#263244" stroke-width="1"/>
  <circle cx="24" cy="20" r="5.5" fill="#FB7185"/>
  <circle cx="44" cy="20" r="5.5" fill="#FBBF24"/>
  <circle cx="64" cy="20" r="5.5" fill="#4ADE80"/>
  <text x="550" y="24" text-anchor="middle" fill="#94A3B8" class="mono" font-size="12">neofetch --vinyaos</text>

  <!-- Left: Custom VinyaOS Geometric Logo -->
  <rect x="44" y="72" width="232" height="232" rx="28" fill="#111827" stroke="#263244" stroke-width="1.8"/>
  <path d="M68 122 H94 L106 134" fill="none" stroke="#263244" stroke-width="2"/>
  <circle cx="68" cy="122" r="3.5" fill="#38BDF8"/>
  <path d="M252 122 H226 L214 134" fill="none" stroke="#263244" stroke-width="2"/>
  <circle cx="252" cy="122" r="3.5" fill="#A78BFA"/>
  <path d="M72 246 H102 L118 230" fill="none" stroke="#263244" stroke-width="2"/>
  <circle cx="72" cy="246" r="3.5" fill="#4ADE80"/>
  <path d="M248 246 H218 L202 230" fill="none" stroke="#263244" stroke-width="2"/>
  <circle cx="248" cy="246" r="3.5" fill="#38BDF8"/>
  <path d="M98 118 L130 118 L160 206 L190 118 L222 118 L174 252 L146 252 Z" fill="url(#nfV)"/>
  <path d="M114 126 L160 232 L206 126" fill="none" stroke="#080D14" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>
  <circle cx="160" cy="232" r="6" fill="#080D14" stroke="#4ADE80" stroke-width="2.5"/>
  <text x="160" y="328" text-anchor="middle" fill="#94A3B8" class="mono" font-size="11.5">VinyaOS v1.0.0</text>

  <!-- Right: Neofetch System Metadata -->
  <text x="330" y="74" fill="#4ADE80" class="mono" font-size="15" font-weight="700">{safe_text(os_info['hostname'])}</text>
  <line x1="330" y1="84" x2="620" y2="84" stroke="#263244" stroke-width="1.2"/>
{chr(10).join(row_svg)}
{chr(10).join(swatches_svg)}
</svg>
"""


def render_system_monitor_svg(stats: dict[str, Any]) -> str:
    repo_count = stats.get("original_repo_count", 0)
    stars = stats.get("total_stars", 0)
    updated = stats.get("last_updated_utc", "N/A")
    processes = stats.get("running_processes", [])[:5]
    langs = stats.get("language_distribution", [])[:5]
    logs = stats.get("system_logs", [])[:5]

    proc_rows = []
    py = 158
    for p in processes:
        proc_rows.append(
            f'  <text x="36" y="{py}" fill="#E2E8F0" class="mono" font-size="11.5">{safe_text(p["name"], 26)}</text>'
            f'<text x="240" y="{py}" fill="#38BDF8" class="mono" font-size="11">{safe_text(p.get("language", "Multi"), 12)}</text>'
            f'<text x="320" y="{py}" fill="#94A3B8" class="mono" font-size="11">{safe_text(p.get("updated_at", ""), 12)}</text>'
        )
        py += 26

    lang_rows = []
    ly = 158
    for item in langs:
        lang = item["language"]
        pct = float(item["percent"])
        bar_w = max(8, int((pct / 100.0) * 190))
        color = LANG_COLORS.get(lang, "#94A3B8")
        lang_rows.append(
            f'  <text x="424" y="{ly}" fill="#E2E8F0" class="mono" font-size="11.5">{safe_text(lang, 14)}</text>'
            f'<rect x="520" y="{ly - 10}" width="190" height="10" rx="5" fill="#080D14" stroke="#263244" stroke-width="1"/>'
            f'<rect x="520" y="{ly - 10}" width="{bar_w}" height="10" rx="5" fill="{color}"/>'
            f'<text x="720" y="{ly}" fill="#94A3B8" class="mono" font-size="11">{pct:.1f}% ({item["count"]})</text>'
        )
        ly += 26

    log_rows = []
    gy = 158
    if logs:
        for ev in logs:
            line = f"{ev['date']} · {ev['repo']}: {ev['action']}"
            log_rows.append(
                f'  <text x="802" y="{gy}" fill="#4ADE80" class="mono" font-size="10.5">&gt;</text>'
                f'<text x="816" y="{gy}" fill="#94A3B8" class="mono" font-size="10.5">{safe_text(line, 36)}</text>'
            )
            gy += 26
    else:
        log_rows.append(
            '  <text x="802" y="158" fill="#94A3B8" class="mono" font-size="11">No recent public events in window.</text>'
        )

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1100 340" width="1100" height="340" role="img" aria-label="VinyaOS System Monitor Dashboard">
  <defs>
    <style>
      .mono {{ font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace; }}
      .sans {{ font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif; }}
    </style>
  </defs>

  <rect x="1" y="1" width="1098" height="338" rx="14" fill="#080D14" stroke="#263244" stroke-width="2"/>
  <path d="M1 15 C1 7 7 1 15 1 H1085 C1093 1 1099 7 1099 15 V38 H1 Z" fill="#111827"/>
  <line x1="1" y1="38" x2="1099" y2="38" stroke="#263244" stroke-width="1"/>
  <circle cx="24" cy="20" r="5.5" fill="#FB7185"/>
  <circle cx="44" cy="20" r="5.5" fill="#FBBF24"/>
  <circle cx="64" cy="20" r="5.5" fill="#4ADE80"/>
  <text x="550" y="24" text-anchor="middle" fill="#94A3B8" class="mono" font-size="12">system-monitor --github-telemetry</text>

  <!-- Top KPI Strip -->
  <rect x="20" y="52" width="335" height="48" rx="8" fill="#111827" stroke="#263244" stroke-width="1"/>
  <text x="36" y="71" fill="#94A3B8" class="mono" font-size="10.5">ORIGINAL PUBLIC REPOSITORIES</text>
  <text x="36" y="90" fill="#38BDF8" class="mono" font-size="16" font-weight="700">{repo_count} active</text>

  <rect x="372" y="52" width="355" height="48" rx="8" fill="#111827" stroke="#263244" stroke-width="1"/>
  <text x="388" y="71" fill="#94A3B8" class="mono" font-size="10.5">TOTAL PUBLIC STARS</text>
  <text x="388" y="90" fill="#FBBF24" class="mono" font-size="16" font-weight="700">{stars} stars</text>

  <rect x="744" y="52" width="336" height="48" rx="8" fill="#111827" stroke="#263244" stroke-width="1"/>
  <text x="760" y="71" fill="#94A3B8" class="mono" font-size="10.5">LAST SUCCESSFUL SYNC</text>
  <text x="760" y="90" fill="#4ADE80" class="mono" font-size="14" font-weight="700">{safe_text(updated, 28)}</text>

  <!-- Panel 1: Running Processes -->
  <rect x="20" y="114" width="372" height="196" rx="10" fill="#111827" stroke="#263244" stroke-width="1"/>
  <text x="36" y="136" fill="#38BDF8" class="mono" font-size="12" font-weight="700">RUNNING PROCESSES (RECENT REPOS)</text>
{chr(10).join(proc_rows)}

  <!-- Panel 2: Resource Utilization (Repo Language Distribution) -->
  <rect x="408" y="114" width="364" height="196" rx="10" fill="#111827" stroke="#263244" stroke-width="1"/>
  <text x="424" y="136" fill="#A78BFA" class="mono" font-size="12" font-weight="700">REPO LANGUAGE DISTRIBUTION</text>
{chr(10).join(lang_rows)}
  <text x="424" y="298" fill="#94A3B8" class="sans" font-size="10">Note: Primary repository language share, not skill proficiency.</text>

  <!-- Panel 3: System Logs -->
  <rect x="788" y="114" width="292" height="196" rx="10" fill="#111827" stroke="#263244" stroke-width="1"/>
  <text x="802" y="136" fill="#4ADE80" class="mono" font-size="12" font-weight="700">SYSTEM LOGS (PUBLIC ACTIVITY)</text>
{chr(10).join(log_rows)}

  <!-- Footer -->
  <text x="20" y="328" fill="#94A3B8" class="mono" font-size="10.5">Telemetry source: GitHub REST API (public non-fork repositories only)</text>
</svg>
"""


def main() -> int:
    if not STATS_PATH.exists():
        print("github_stats.json not found; run fetch_github_data.py first.", file=sys.stderr)
        return 1

    config = load_config()
    stats = json.loads(STATS_PATH.read_text(encoding="utf-8"))

    GENERATED_DIR.mkdir(parents=True, exist_ok=True)
    (GENERATED_DIR / "neofetch-panel.svg").write_text(
        render_neofetch_svg(config, stats), encoding="utf-8"
    )
    (GENERATED_DIR / "system-monitor.svg").write_text(
        render_system_monitor_svg(stats), encoding="utf-8"
    )
    print("Generated neofetch-panel.svg and system-monitor.svg")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
