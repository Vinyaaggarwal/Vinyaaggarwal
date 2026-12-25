#!/usr/bin/env python3
"""Validate all SVG assets and README relative links."""

from __future__ import annotations

import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent


def validate_svg(path: Path) -> list[str]:
    errors: list[str] = []
    try:
        raw = path.read_text(encoding="utf-8")
    except OSError as exc:
        return [f"{path}: cannot read ({exc})"]

    if "<script" in raw.lower() or "javascript:" in raw.lower():
        errors.append(f"{path}: contains disallowed script/javascript URI")

    try:
        root = ET.fromstring(raw)
    except ET.ParseError as exc:
        return [f"{path}: invalid XML ({exc})"]

    tag = root.tag.split("}")[-1]
    if tag != "svg":
        errors.append(f"{path}: root tag is '{tag}', expected 'svg'")
    if "viewBox" not in root.attrib:
        errors.append(f"{path}: missing viewBox attribute")
    if "aria-label" not in root.attrib:
        errors.append(f"{path}: missing aria-label attribute")
    return errors


def validate_readme_links(readme_path: Path) -> list[str]:
    if not readme_path.exists():
        return [f"{readme_path}: README.md not found"]
    text = readme_path.read_text(encoding="utf-8")
    errors: list[str] = []

    # Check HTML img src and markdown image/link relative paths
    img_srcs = re.findall(r'src="([^"]+)"', text)
    md_links = re.findall(r'\]\(([^)]+)\)', text)
    for target in [*img_srcs, *md_links]:
        if target.startswith(("http://", "https://", "#", "mailto:")):
            continue
        clean = target.split("#", 1)[0].split("?", 1)[0]
        if not clean:
            continue
        if not (ROOT / clean).exists():
            errors.append(f"README broken relative path: {clean}")
    return errors


def main() -> int:
    svg_files = sorted((ROOT / "assets").rglob("*.svg"))
    if not svg_files:
        print("No SVG files found under assets/", file=sys.stderr)
        return 1

    all_errors: list[str] = []
    for svg in svg_files:
        all_errors.extend(validate_svg(svg))

    all_errors.extend(validate_readme_links(ROOT / "README.md"))

    if all_errors:
        for err in all_errors:
            print(f"ERROR: {err}", file=sys.stderr)
        return 1

    print(f"Validated {len(svg_files)} SVG file(s) and README relative links successfully.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
