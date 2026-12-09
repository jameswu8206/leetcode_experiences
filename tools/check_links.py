"""Check that relative Markdown links in this repo point to existing files.

Usage: python3 tools/check_links.py   (exit code 1 if any link is broken)
External (http/https) links and pure #anchors are not checked.
"""
import pathlib
import re
import sys
from urllib.parse import unquote

ROOT = pathlib.Path(__file__).resolve().parent.parent
LINK = re.compile(r"\]\(([^)\s]+)\)")


def broken_links():
    for md in sorted(ROOT.rglob("*.md")):
        if ".git" in md.parts:
            continue
        for target in LINK.findall(md.read_text(encoding="utf-8")):
            if target.startswith(("http://", "https://", "#", "mailto:")):
                continue
            path = unquote(target.split("#", 1)[0])
            if not (md.parent / path).exists():
                yield md.relative_to(ROOT), target


if __name__ == "__main__":
    bad = list(broken_links())
    for src, target in bad:
        print(f"{src}: broken link -> {target}")
    print(f"{len(bad)} broken link(s)")
    sys.exit(1 if bad else 0)
