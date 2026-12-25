#!/usr/bin/env python3
"""Fetch public GitHub metadata safely with rate-limit handling and fallback."""

from __future__ import annotations

import json
import os
import sys
import urllib.error
import urllib.request
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from discover_repositories import filter_original_public_repos, load_config


ROOT = Path(__file__).resolve().parent.parent
OUTPUT_PATH = ROOT / "assets" / "generated" / "github_stats.json"
API_BASE = "https://api.github.com"


def _build_headers(token: str | None = None) -> dict[str, str]:
    headers = {
        "User-Agent": "VinyaOS-Profile-Automation/1.0",
        "Accept": "application/vnd.github+json",
    }
    if token:
        headers["Authorization"] = f"Bearer {token}"
    return headers


def fetch_json(url: str, token: str | None = None, timeout: int = 20) -> Any:
    req = urllib.request.Request(url, headers=_build_headers(token))
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        remaining = resp.headers.get("X-RateLimit-Remaining")
        if remaining is not None and int(remaining) == 0:
            print("Warning: GitHub API rate limit reached after this call.", file=sys.stderr)
        return json.loads(resp.read().decode("utf-8"))


def summarize_event(event: dict[str, Any]) -> dict[str, str] | None:
    """Convert a public GitHub event into a safe, concise log entry."""
    etype = event.get("type", "Event")
    repo_name = (event.get("repo") or {}).get("name", "")
    # Strip owner prefix for readability if owned by user
    short_repo = repo_name.split("/", 1)[-1] if "/" in repo_name else repo_name
    created = (event.get("created_at") or "")[:10]
    payload = event.get("payload") or {}

    if etype == "PushEvent":
        commits = payload.get("size") or len(payload.get("commits") or [])
        action_text = f"pushed {commits} commit(s)" if commits else "pushed updates"
    elif etype == "CreateEvent":
        ref_type = payload.get("ref_type", "branch")
        action_text = f"created {ref_type}"
    elif etype == "PullRequestEvent":
        action_text = f"PR {payload.get('action', 'updated')}"
    elif etype == "IssuesEvent":
        action_text = f"issue {payload.get('action', 'updated')}"
    elif etype == "WatchEvent":
        action_text = "starred repository"
    else:
        action_text = etype.replace("Event", "").lower()

    if not short_repo:
        return None
    return {
        "date": created or "recent",
        "repo": short_repo,
        "action": action_text,
    }


def build_stats_payload(
    user_data: dict[str, Any],
    repos_data: list[dict[str, Any]],
    events_data: list[dict[str, Any]],
    config: dict[str, Any],
) -> dict[str, Any]:
    original_repos = filter_original_public_repos(repos_data, config)
    original_repos.sort(key=lambda r: r.get("updated_at") or "", reverse=True)

    total_stars = sum(int(r.get("stargazers_count") or 0) for r in original_repos)

    lang_counts: Counter[str] = Counter()
    for repo in original_repos:
        lang = repo.get("language")
        if lang:
            lang_counts[lang] += 1

    total_with_lang = sum(lang_counts.values()) or 1
    language_distribution = [
        {
            "language": lang,
            "count": count,
            "percent": round((count / total_with_lang) * 100, 1),
        }
        for lang, count in lang_counts.most_common(6)
    ]

    running_processes = [
        {
            "name": r["name"],
            "language": r.get("language") or "Multi",
            "stars": int(r.get("stargazers_count") or 0),
            "updated_at": (r.get("updated_at") or "")[:10],
            "url": r.get("html_url") or f"https://github.com/Vinyaaggarwal/{r['name']}",
        }
        for r in original_repos[:6]
    ]

    excluded = {
        config.get("exclusions", {}).get("profile_repo", ""),
        *config.get("exclusions", {}).get("private_repos", []),
        *config.get("exclusions", {}).get("forked_repos", []),
    }
    system_logs: list[dict[str, str]] = []
    for ev in events_data:
        summary = summarize_event(ev)
        if not summary:
            continue
        if summary["repo"] in excluded:
            continue
        system_logs.append(summary)
        if len(system_logs) >= 6:
            break

    now_utc = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    return {
        "username": config["profile"]["username"],
        "public_repos_total": int(user_data.get("public_repos") or len(original_repos)),
        "original_repo_count": len(original_repos),
        "total_stars": total_stars,
        "followers": int(user_data.get("followers") or 0),
        "language_distribution": language_distribution,
        "running_processes": running_processes,
        "system_logs": system_logs,
        "last_updated_utc": now_utc,
    }


def main() -> int:
    config = load_config()
    username = config["profile"]["username"]
    token = os.getenv("GITHUB_TOKEN") or os.getenv("GH_TOKEN") or None

    try:
        user_data = fetch_json(f"{API_BASE}/users/{username}", token=token)
        repos_data = fetch_json(
            f"{API_BASE}/users/{username}/repos?per_page=100&sort=updated",
            token=token,
        )
        events_data = fetch_json(
            f"{API_BASE}/users/{username}/events/public?per_page=30",
            token=token,
        )
    except (urllib.error.URLError, urllib.error.HTTPError, TimeoutError) as exc:
        print(f"GitHub API fetch failed: {exc}", file=sys.stderr)
        if OUTPUT_PATH.exists():
            print("Preserving last successful github_stats.json.", file=sys.stderr)
            return 0
        return 1

    payload = build_stats_payload(user_data, repos_data, events_data, config)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    print(f"Updated {OUTPUT_PATH} ({payload['original_repo_count']} original repos)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
