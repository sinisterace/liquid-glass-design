#!/usr/bin/env python3
"""Validate the standalone Liquid Glass Design package with the Python standard library."""

from __future__ import annotations

import json
import re
import struct
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REQUIRED = [
    "SKILL.md",
    "README.md",
    "VALIDATION.md",
    "LICENSE",
    "styles.css",
    "references/design-tokens.json",
    "references/visual-rules.md",
    "references/motion-rules.md",
    "references/icon-guide.md",
    "references/hyperframe-guide.md",
    "references/review-checklist.md",
    "examples/prompts.md",
    "examples/standalone.html",
    "assets/icons/home.svg",
    "assets/icons/library.svg",
    "assets/icons/activity.svg",
    "assets/icons/security.svg",
    "assets/icons/settings.svg",
    "assets/icons/export.svg",
    "assets/images/light-dashboard.png",
    "assets/images/dark-dashboard.png",
    "assets/images/icon-sheet.png",
    "assets/images/icon-sheet-dark.png",
    "assets/images/good-vs-bad.png",
    "assets/images/motion-storyboard.png",
]
LINK_RE = re.compile(r"!?\[[^\]]*\]\(([^)]+)\)")


def fail(message: str) -> None:
    raise ValueError(message)


def validate_frontmatter(path: Path) -> None:
    text = path.read_text(encoding="utf-8")
    match = re.match(r"^---\n(.*?)\n---\n", text, re.DOTALL)
    if not match:
        fail("SKILL.md must begin with YAML frontmatter")
    frontmatter = match.group(1)
    if not re.search(r"^name: liquid-glass-design$", frontmatter, re.MULTILINE):
        fail("SKILL.md has an unexpected skill name")
    description = re.search(r"^description: (.+)$", frontmatter, re.MULTILINE)
    if not description or len(description.group(1)) < 80:
        fail("SKILL.md needs a specific retrieval description")
    for trigger in ("interfaces", "icons", "video"):
        if trigger not in description.group(1).lower():
            fail(f"Skill description does not mention {trigger}")


def validate_tokens(path: Path) -> None:
    data = json.loads(path.read_text(encoding="utf-8"))
    for theme in ("light", "dark"):
        for role in ("base", "ink", "inkSoft", "glassFill", "glassEdge"):
            if role not in data["color"][theme]:
                fail(f"Missing {theme}.{role} token")
    if data["motion"]["pressScale"]["$value"] >= 1:
        fail("Press scale must contract the control")
    if data["motion"]["hoverScale"]["$value"] <= 1:
        fail("Hover scale must expand the control")
    if data["icon"]["minimumSize"]["$value"] != "16px":
        fail("Icon minimum size must remain testable at 16px")


def validate_png(path: Path) -> None:
    raw = path.read_bytes()
    if raw[:8] != b"\x89PNG\r\n\x1a\n" or raw[12:16] != b"IHDR":
        fail(f"{path.relative_to(ROOT)} is not a valid PNG")
    width, height = struct.unpack(">II", raw[16:24])
    if width < 1200 or height < 800:
        fail(f"{path.relative_to(ROOT)} is too small for a reference image")
    if len(raw) < 50_000:
        fail(f"{path.relative_to(ROOT)} appears empty or incomplete")


def validate_css(path: Path) -> None:
    text = path.read_text(encoding="utf-8")
    if text.count("{") != text.count("}"):
        fail("styles.css has unbalanced braces")
    for selector in (".liquid-glass-page", ".liquid-glass", ".liquid-glass-button", ":root.dark"):
        if selector not in text:
            fail(f"styles.css is missing {selector}")
    if "@import" in text:
        fail("styles.css must not depend on remote CSS imports")


def validate_svg(path: Path) -> None:
    root = ET.fromstring(path.read_text(encoding="utf-8"))
    if root.attrib.get("viewBox") != "0 0 24 24":
        fail(f"{path.relative_to(ROOT)} must use the documented 24px grid")
    if root.attrib.get("stroke") != "currentColor":
        fail(f"{path.relative_to(ROOT)} must inherit semantic text color")
    if any(element.tag.endswith("script") for element in root.iter()):
        fail(f"{path.relative_to(ROOT)} contains executable content")


def validate_html(path: Path) -> None:
    text = path.read_text(encoding="utf-8")
    if '../styles.css' not in text or 'class="liquid-glass-page"' not in text:
        fail("standalone.html must exercise the supplied stylesheet")
    if "onclick=\"document.documentElement.classList.toggle('dark')\"" not in text:
        fail("standalone.html must exercise the dark theme")


def validate_links(path: Path) -> None:
    text = path.read_text(encoding="utf-8")
    for target in LINK_RE.findall(text):
        target = target.split("#", 1)[0].strip()
        if not target or target.startswith(("http://", "https://", "mailto:")):
            continue
        resolved = (path.parent / target).resolve()
        if ROOT not in resolved.parents and resolved != ROOT:
            fail(f"Link escapes package: {target}")
        if not resolved.exists():
            fail(f"Broken link in {path.relative_to(ROOT)}: {target}")


def validate_public_copy(path: Path) -> None:
    text = path.read_text(encoding="utf-8").lower()
    for marker in ("/dev-server", "/mnt/", "/tmp/", "todo", "tbd"):
        if marker in text:
            fail(f"Unresolved or local marker {marker!r} in {path.relative_to(ROOT)}")


def main() -> int:
    for relative in REQUIRED:
        if not (ROOT / relative).is_file():
            fail(f"Missing required file: {relative}")
    validate_frontmatter(ROOT / "SKILL.md")
    validate_tokens(ROOT / "references/design-tokens.json")
    validate_css(ROOT / "styles.css")
    validate_html(ROOT / "examples/standalone.html")
    for relative in REQUIRED:
        path = ROOT / relative
        if path.suffix == ".png":
            validate_png(path)
        elif path.suffix == ".svg":
            validate_svg(path)
        elif path.suffix in {".md", ".json", ".css", ".html"}:
            validate_public_copy(path)
        if path.suffix == ".md":
            validate_links(path)
    print(f"PASS: {len(REQUIRED)} required files and structural smoke checks passed; manual copy and visual review required")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (ValueError, json.JSONDecodeError) as error:
        print(f"FAIL: {error}", file=sys.stderr)
        raise SystemExit(1)
