import sys
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

from discover_repositories import filter_original_public_repos, load_config  # noqa: E402
from fetch_github_data import build_stats_payload  # noqa: E402
from generate_assets import render_neofetch_svg, render_system_monitor_svg, safe_text  # noqa: E402
from validate_assets import validate_svg  # noqa: E402


def test_filter_excludes_private_fork_and_profile():
    config = load_config()
    sample = [
        {"name": "Tomato-Live", "private": False, "fork": False},
        {"name": "Expense-tracker", "private": True, "fork": False},
        {"name": "forage-midas", "private": False, "fork": True},
        {"name": "Vinyaaggarwal", "private": False, "fork": False},
    ]
    result = filter_original_public_repos(sample, config)
    assert [r["name"] for r in result] == ["Tomato-Live"]


def test_safe_text_escapes_xml():
    escaped = safe_text('<script>alert("x")</script> & more', max_len=100)
    assert "<script>" not in escaped
    assert "&lt;script&gt;" in escaped
    assert "&amp;" in escaped


def test_svg_generation_produces_valid_xml():
    config = load_config()
    user_data = {"public_repos": 20, "followers": 5}
    repos_data = [
        {
            "name": "Tomato-Live",
            "private": False,
            "fork": False,
            "language": "Python",
            "stargazers_count": 2,
            "updated_at": "2026-12-24T10:00:00Z",
            "html_url": "https://github.com/Vinyaaggarwal/Tomato-Live",
        }
    ]
    events_data = [
        {
            "type": "PushEvent",
            "repo": {"name": "Vinyaaggarwal/Tomato-Live"},
            "created_at": "2026-12-24T10:00:00Z",
            "payload": {"size": 1},
        }
    ]
    stats = build_stats_payload(user_data, repos_data, events_data, config)
    assert stats["original_repo_count"] == 1
    assert stats["total_stars"] == 2

    nf_svg = render_neofetch_svg(config, stats)
    sm_svg = render_system_monitor_svg(stats)
    assert "1 original public repositories" in nf_svg
    assert "1 original public repositories" in sm_svg
    assert "TOTAL PUBLIC STARS" not in sm_svg
    assert ET.fromstring(nf_svg).tag.endswith("svg")
    assert ET.fromstring(sm_svg).tag.endswith("svg")


def test_all_existing_svgs_are_valid():
    svgs = list((ROOT / "assets").rglob("*.svg"))
    assert len(svgs) >= 31
    for svg in svgs:
        assert validate_svg(svg) == []
