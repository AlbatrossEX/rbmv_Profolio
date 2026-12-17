#!/usr/bin/env python3
"""Claude Code Stop hook: ask Claude to update README.md after a major change.

Runs when Claude finishes a turn. If the uncommitted code changes are "major"
and were made after README.md was last touched, it blocks the stop once and
tells Claude to bring README.md up to date (or to say why no update is needed).

"Major" means any of:
  * a .py file was added, deleted or renamed (rename = delete + add)
  * requirements.txt changed
  * at least MIN_LINES lines changed across .py files
"""
import json
import os
import subprocess
import sys
from pathlib import Path

MIN_LINES = 30
CODE_SUFFIXES = (".py",)
ALWAYS_MAJOR = {"requirements.txt"}
README = "README.md"


def git(*args: str) -> str:
    return subprocess.run(["git", *args], capture_output=True, text=True, check=False).stdout


def main() -> int:
    try:
        event = json.load(sys.stdin)
    except Exception:
        event = {}
    # Second stop in a row: Claude has already been asked once, let it finish.
    if event.get("stop_hook_active"):
        return 0

    root = Path(os.environ.get("CLAUDE_PROJECT_DIR") or git("rev-parse", "--show-toplevel").strip() or ".")
    os.chdir(root)
    if not git("rev-parse", "--is-inside-work-tree").strip():
        return 0

    def is_code(p: str) -> bool:
        return (p.endswith(CODE_SUFFIXES) or p in ALWAYS_MAJOR) and not p.startswith(".claude/") and p != "scripts/readme_guard.py"

    changed, lines, structural = [], 0, []
    for row in git("diff", "HEAD", "--numstat", "--no-renames").splitlines():
        added, deleted, path = row.split("\t", 2)
        if not is_code(path):
            continue
        changed.append(path)
        if added.isdigit() and deleted.isdigit():
            lines += int(added) + int(deleted)
        if path in ALWAYS_MAJOR:
            structural.append(f"{path} changed")
    for row in git("diff", "HEAD", "--name-status", "--no-renames").splitlines():
        status, *paths = row.split("\t")
        if status[0] in "AD" and any(p.endswith(CODE_SUFFIXES) for p in paths):
            structural.append(f"{status[0]} {' -> '.join(paths)}")
    for path in git("ls-files", "--others", "--exclude-standard").splitlines():
        if is_code(path):
            changed.append(path)
            structural.append(f"new file {path}")

    if not changed or (lines < MIN_LINES and not structural):
        return 0

    # Only nag if code was edited after README.md (or after the last reminder).
    stamp = root / ".claude" / ".readme_checked"
    newest_code = max((root / p).stat().st_mtime for p in changed if (root / p).exists()) if changed else 0
    last_seen = max(
        (root / README).stat().st_mtime if (root / README).exists() else 0,
        stamp.stat().st_mtime if stamp.exists() else 0,
    )
    if newest_code <= last_seen:
        return 0
    stamp.parent.mkdir(exist_ok=True)
    stamp.touch()

    detail = "; ".join(structural[:8]) or f"{lines} changed lines in code"
    reason = (
        f"Major code change since the last commit ({detail}). Before finishing, review README.md "
        "and update any section this change affects (what is replicated, usage/CLI flags, outputs, "
        "assumptions, results, repository structure). Follow the README rules in CLAUDE.md. "
        "If nothing in README.md needs to change, say so in one line and stop."
    )
    print(json.dumps({"decision": "block", "reason": reason}))
    return 0


if __name__ == "__main__":
    sys.exit(main())
