#!/usr/bin/env python3
"""Claude Code Stop hook: nudge a Pain+Reflection close-out on decision-flavored
sessions. Fires at most once per session.

Two guards stack:
- stop_hook_active: suppresses an immediate re-block loop within one continuation.
- session marker: a per-session_id cache file so the nudge fires only once across
  the whole session, not at every Stop. Markers live in a temp cache dir and are
  ephemeral (cleared on reboot / temp sweep)."""
import hashlib, json, os, re, sys, tempfile
from pathlib import Path

KEYWORDS = re.compile(
    r"\b(decid\w*|tradeoff\w*|post[- ]?mortem|went wrong|mistake\w*|"
    r"disagree\w*|should (we|i)|root cause|principle\w*)\b", re.I)

MARKER_DIR = Path(tempfile.gettempdir()) / "dalio-reflect-nudge"


def _marker_for(session_id):
    """Cache file path for this session, or None if no session id was supplied."""
    if not session_id:
        return None
    digest = hashlib.sha1(session_id.encode()).hexdigest()[:16]
    return MARKER_DIR / f"{digest}.nudged"


def main():
    try:
        payload = json.load(sys.stdin)
    except Exception:
        sys.exit(0)
    if payload.get("stop_hook_active"):
        sys.exit(0)  # already nudged once; let the session end
    marker = _marker_for(payload.get("session_id", ""))
    if marker and marker.exists():
        sys.exit(0)  # already nudged this session; stay quiet for the rest of it
    transcript_path = payload.get("transcript_path", "")
    text = ""
    try:
        with open(transcript_path) as f:
            text = f.read()
    except Exception:
        sys.exit(0)
    # Only nudge on substantial, decision-flavored sessions
    if len(text) < 8000 or not KEYWORDS.search(text):
        sys.exit(0)
    if marker:  # record that this session has now been nudged
        try:
            MARKER_DIR.mkdir(parents=True, exist_ok=True)
            marker.touch()
        except OSError:
            pass  # cache unavailable — degrade to per-Stop behavior, never crash
    print(json.dumps({
        "decision": "block",
        "reason": ("Before ending: this session involved a decision or "
                   "post-mortem. Ask the user one closing question — is there "
                   "a principle worth logging via "
                   "scripts/principles.py add? If yes, draft the Principle "
                   "Card for them. If they decline, end normally.")
    }))


if __name__ == "__main__":
    main()
