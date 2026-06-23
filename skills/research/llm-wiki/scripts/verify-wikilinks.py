#!/usr/bin/env python3
"""Verify all Obsidian wikilinks in concepts/ and queries/ resolve correctly.

Resolves wikilinks using Obsidian's basename-matching rules:
- [[cv-superhumps]] → checks for any *.md file named cv-superhumps anywhere in the vault
- [[queries/foo]] → checks for queries/foo.md
- [[raw/papers/bar.md]] → checks for raw/papers/bar.md

Usage:
    cd ~/wiki
    python3 scripts/verify-wikilinks.py

Setup:
    Copy this script to your wiki's scripts/ directory, or run from any
    location with WIKI_PATH set.
"""

import os
import re
import sys

wiki_dir = os.environ.get("WIKI_PATH", os.path.expanduser("~/wiki"))

# Collect all .md file basenames (without .md) and relative paths
all_files = []
for root, dirs, files in os.walk(wiki_dir):
    # Skip hidden dirs and _archive
    dirs[:] = [d for d in dirs if not d.startswith(".") and d != "_archive"]
    for f in files:
        if f.endswith(".md"):
            all_files.append(os.path.join(root, f))

all_basenames = {os.path.splitext(os.path.basename(f))[0] for f in all_files}
all_relative = {os.path.relpath(f, wiki_dir) for f in all_files}
all_nomd = {os.path.relpath(f, wiki_dir).replace(".md", "") for f in all_files}
all_full = set(all_files)

def resolve_wikilink(target: str) -> bool:
    """Check if an Obsidian wikilink target resolves to a file."""
    target = target.split("|")[0].strip()
    target = target.split("#")[0]

    # External URLs always resolve
    if target.startswith("http"):
        return True

    # Exact relative match
    if target in all_relative or target in all_nomd:
        return True

    # Basename match (Obsidian's default resolution)
    basename = os.path.splitext(os.path.basename(target))[0]
    if basename in all_basenames:
        return True

    # Try literal path
    full = os.path.join(wiki_dir, target)
    if os.path.exists(full) or os.path.exists(full + ".md"):
        return True

    return False


def main():
    # Scan only concept and query pages (not raw/ files)
    scan_dirs = [
        os.path.join(wiki_dir, "concepts"),
        os.path.join(wiki_dir, "queries"),
        os.path.join(wiki_dir, "index.md"),
    ]

    broken = []
    total = 0
    skipped_raw = 0

    for scan_path in scan_dirs:
        if os.path.isdir(scan_path):
            files = [os.path.join(scan_path, f) for f in os.listdir(scan_path)
                     if f.endswith(".md")]
        elif os.path.isfile(scan_path):
            files = [scan_path]
        else:
            continue

        for filepath in files:
            with open(filepath) as f:
                content = f.read()
            rel = os.path.relpath(filepath, wiki_dir)

            for m in re.finditer(r"\[\[([^\]]+)\]\]", content):
                link_text = m.group(1)
                target = link_text.split("|")[0].strip()

                if target.startswith("raw/papers/"):
                    skipped_raw += 1
                    continue
                if target.startswith("http") or target.startswith("#"):
                    continue

                total += 1
                if not resolve_wikilink(target):
                    broken.append(f"  {rel}: [[{link_text}]]")

    print(f"Wikilinks checked (non-raw): {total}")
    print(f"Skipped raw/papers: {skipped_raw}")
    print(f"Broken links: {len(broken)}")
    if broken:
        for b in broken:
            print(b)
        sys.exit(1)
    else:
        print("  ✓ All concept/query wikilinks resolve successfully!")


if __name__ == "__main__":
    main()
