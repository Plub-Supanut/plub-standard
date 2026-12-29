#!/usr/bin/env python3
"""Validate the Plub-Supanut Project Standard repo itself.

Checks:
1. Every relative Markdown link in *.md points at a file that exists.
2. Every git tag vX.Y.Z has a hand-written release notes file docs/releases/vX.Y.Z.md.
3. Required files exist (README, GITHUB_STANDARD, CHANGELOG, LICENSE, templates, hygiene).
4. Each release notes file is non-trivial (>= 10 lines).

Exit code 1 on any failure. No third-party dependencies.
"""
from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LINK_RE = re.compile(r"\[[^\]]*\]\(([^)]+)\)")

REQUIRED = [
    "README.md",
    "GITHUB_STANDARD.md",
    "CHANGELOG.md",
    "LICENSE",
    ".gitignore",
    ".gitattributes",
    ".editorconfig",
    ".github/pull_request_template.md",
    ".github/ISSUE_TEMPLATE/proposal.yml",
    ".github/workflows/ci.yml",
]

errors: list[str] = []


def check_required() -> None:
    for rel in REQUIRED:
        if not (ROOT / rel).is_file():
            errors.append(f"missing required file: {rel}")


def check_links() -> None:
    for md in sorted(ROOT.glob("*.md")):
        text = md.read_text(encoding="utf-8")
        for raw in LINK_RE.findall(text):
            target = raw.strip().split()[0].strip("<>")
            if target.startswith(("http://", "https://", "mailto:", "#")):
                continue
            path_part = target.split("#", 1)[0]
            if not path_part:
                continue
            candidate = (md.parent / path_part).resolve()
            if not candidate.exists():
                errors.append(f"broken relative link in {md.name}: {target}")


def tags() -> list[str]:
    try:
        out = subprocess.run(
            ["git", "tag", "--list", "v*"],
            cwd=ROOT, capture_output=True, text=True, check=True,
        ).stdout
    except Exception as exc:  # git not available (e.g. shallow export)
        print(f"note: skipped tag check ({exc})")
        return []
    return sorted(t for t in out.split() if t)


def check_release_notes() -> None:
    for tag in tags():
        note = ROOT / "docs" / "releases" / f"{tag}.md"
        if not note.is_file():
            errors.append(f"tag {tag} has no docs/releases/{tag}.md")
        elif len(note.read_text(encoding="utf-8").splitlines()) < 10:
            errors.append(f"docs/releases/{tag}.md looks too short (<10 lines)")


def check_changelog() -> None:
    cl = (ROOT / "CHANGELOG.md").read_text(encoding="utf-8")
    for tag in tags():
        if f"[{tag[1:]}]" not in cl:
            errors.append(f"CHANGELOG.md has no entry for {tag}")


def main() -> int:
    check_required()
    check_links()
    check_release_notes()
    check_changelog()
    if errors:
        print(f"FAIL — {len(errors)} problem(s):")
        for e in errors:
            print(f"  - {e}")
        return 1
    print("OK — required files, relative links, release notes and CHANGELOG all check out.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
