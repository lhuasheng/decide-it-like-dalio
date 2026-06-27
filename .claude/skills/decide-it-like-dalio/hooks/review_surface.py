#!/usr/bin/env python3
"""Claude Code SessionStart hook: surface stale provisional principles.

At session start, lists provisional principles older than REVIEW_DAYS (default
30) so they get promoted, refined, or killed instead of quietly rotting. Prints
to stdout (which Claude Code injects as context). Silent when nothing is stale.

This is the active trigger for the journal's `review` capability: the script can
list stale principles, but nothing calls it until something is registered to —
so this hook registers it to the session lifecycle.
"""
import json, os, sys
from datetime import datetime, timezone
from pathlib import Path

REVIEW_DAYS = int(os.environ.get("PRINCIPLES_REVIEW_DAYS", "30"))

HOME = Path(os.environ.get("PRINCIPLES_HOME", Path.home() / ".principles"))
JOURNAL = HOME / "journal.jsonl"


def main():
    if not JOURNAL.exists():
        return
    now = datetime.now(timezone.utc)
    stale = []
    for line in JOURNAL.read_text().splitlines():
        line = line.strip()
        if not line:
            continue
        try:
            r = json.loads(line)
        except json.JSONDecodeError:
            continue
        if r.get("killed") or r.get("confidence") != "provisional":
            continue
        try:
            age = (now - datetime.fromisoformat(r["created"])).days
        except (KeyError, ValueError):
            continue
        if age >= REVIEW_DAYS:
            stale.append((age, r))
    if not stale:
        return
    stale.sort(key=lambda x: -x[0])
    out = ["<stale-principles note='provisional principles from the user's "
           "Dalio-style journal that are overdue for review; offer to promote, "
           "refine, or kill each via scripts/principles.py'>"]
    for age, r in stale:
        out.append(f"- [{r['id'][:8]}] {r['name']} ({age}d old): "
                   f"WHEN {r['when']} | RULE {r['rule']}")
    out.append("</stale-principles>")
    print("\n".join(out))


if __name__ == "__main__":
    main()
