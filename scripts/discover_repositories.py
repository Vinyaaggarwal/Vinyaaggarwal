#!/usr/bin/env python3
"""Discover and classify public repositories against config.json."""

from __future__ import annotations

import json
import sys
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parent.parent


def load_config(config_path: Path | None = None) -> dict[str, Any]:
    path = config_path or (ROOT / "config.json")
    return json.loads(path.read_text(encoding="utf-8"))


def filter_original_public_repos(
    repos: list[dict[str, Any]],
    config: dict[str, Any],
) -> list[dict[str, Any]]:
    """Return non-private, non-fork repositories excluding the profile repo."""
    exclusions = config.get("exclusions", {})
    excluded_names = {
        exclusions.get("profile_repo", ""),
        *exclusions.get("private_repos", []),
        *exclusions.get("forked_repos", []),
    }
    filtered: list[dict[str, Any]] = []
    for repo in repos:
        if repo.get("private", False):
            continue
        if repo.get("fork", False):
            continue
        if repo.get("name") in excluded_names:
            continue
        filtered.append(repo)
    return filtered


def main() -> int:
    stats_path = ROOT / "assets" / "generated" / "github_stats.json"
    if not stats_path.exists():
        print("github_stats.json not found; run fetch_github_data.py first.", file=sys.stderr)
        return 1
    data = json.loads(stats_path.read_text(encoding="utf-8"))
    print(f"Original public repositories: {data.get('original_repo_count', 0)}")
    print(f"Total stars: {data.get('total_stars', 0)}")
    for proc in data.get("running_processes", []):
        print(f"  - {proc['name']} ({proc.get('language') or 'N/A'}) updated {proc['updated_at']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
