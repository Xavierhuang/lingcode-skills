#!/usr/bin/env python3
"""Extract SKILL.md files from website tutorials' "Use this in LingCode" blocks.

Each tutorial at website/tutorials/*.html ends with a step titled "Use this in
LingCode" that contains a <pre><code>---\\nname: ...\\n---\\n...</code></pre>
block — the user-paste-ready skill body. This script walks every tutorial,
extracts that block, and writes it to skills/<name>/SKILL.md so the plugin
manifest can reference real skill files.

Re-run after editing any tutorial; idempotent.

Usage:
    cd skills-plugin
    python3 scripts/extract-skills.py
"""
from __future__ import annotations

import html
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
TUTORIALS = ROOT.parent / "website" / "tutorials"
SKILLS_OUT = ROOT / "skills"

# Match the first <pre><code>---\nname: ... \n---\n...body...</code></pre>
# that appears AFTER the literal "Use this in LingCode" heading.
BLOCK_RE = re.compile(
    r"Use this in LingCode.*?<pre><code>(---\s*\n.*?)</code></pre>",
    re.DOTALL,
)
NAME_RE = re.compile(r"^name:\s*(\S+)", re.MULTILINE)


def extract_one(html_path: pathlib.Path) -> tuple[str, str] | None:
    text = html_path.read_text(encoding="utf-8")
    m = BLOCK_RE.search(text)
    if not m:
        return None
    body = m.group(1)
    # Tutorials escape <, >, & inside the <code> block; un-escape them
    # so the SKILL.md content is a usable file rather than entity soup.
    body = html.unescape(body).rstrip() + "\n"
    name_m = NAME_RE.search(body)
    if not name_m:
        return None
    return name_m.group(1), body


def main() -> int:
    if not TUTORIALS.is_dir():
        print(f"!! Tutorials dir not found: {TUTORIALS}", file=sys.stderr)
        return 2
    SKILLS_OUT.mkdir(exist_ok=True)
    extracted = 0
    skipped = 0
    for html_path in sorted(TUTORIALS.glob("*.html")):
        result = extract_one(html_path)
        if result is None:
            skipped += 1
            continue
        name, body = result
        skill_dir = SKILLS_OUT / name
        skill_dir.mkdir(parents=True, exist_ok=True)
        (skill_dir / "SKILL.md").write_text(body, encoding="utf-8")
        print(f"  {html_path.name:60s} -> skills/{name}/SKILL.md")
        extracted += 1
    print(f"\nExtracted: {extracted}    Skipped (no SKILL block): {skipped}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
