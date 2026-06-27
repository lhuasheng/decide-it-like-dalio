#!/usr/bin/env python3
"""Claude Code UserPromptSubmit hook: inject matching principles into context.

Reads hook JSON from stdin, keyword-matches the prompt against the principles
journal, and prints matches to stdout (which Claude Code injects as context).
Silent (empty stdout) when nothing matches.
"""
import json, os, re, sys
from pathlib import Path

MIN_SCORE = 2  # raise to reduce noise
TOP = 3

HOME = Path(os.environ.get("PRINCIPLES_HOME", Path.home() / ".principles"))
JOURNAL = HOME / "journal.jsonl"


def tokens(text):
    return set(re.findall(r"[a-z0-9]{3,}", text.lower()))


def main():
    try:
        payload = json.load(sys.stdin)
    except Exception:
        return
    prompt = payload.get("prompt", "")
    if not prompt or not JOURNAL.exists():
        return
    q = tokens(prompt)
    scored = []
    for line in JOURNAL.read_text().splitlines():
        line = line.strip()
        if not line:
            continue
        try:
            r = json.loads(line)
        except json.JSONDecodeError:
            continue
        if r.get("killed"):
            continue
        hay = tokens(" ".join([r.get("name", ""), r.get("when", ""),
                               r.get("rule", ""), r.get("because", ""),
                               " ".join(r.get("tags", []))]))
        score = len(q & hay)
        if score >= MIN_SCORE:
            scored.append((score, r))
    if not scored:
        return
    scored.sort(key=lambda x: -x[0])
    out = ["<past-principles note='from the user's Dalio-style journal; "
           "surface if relevant, ask whether they still hold'>"]
    for score, r in scored[:TOP]:
        out.append(f"- {r['name']}: WHEN {r['when']} | RULE {r['rule']} "
                   f"| confidence={r['confidence']}")
    out.append("</past-principles>")
    print("\n".join(out))


if __name__ == "__main__":
    main()
