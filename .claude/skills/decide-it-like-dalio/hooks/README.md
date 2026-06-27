# Hooks for decide-it-like-dalio (Claude Code)

Two optional hooks that turn the journal from "a file you remember to check"
into ambient infrastructure. Both assume the skill is installed and
`scripts/principles.py` is reachable; adjust paths to where you keep it
(e.g. `~/.claude/skills/decide-it-like-dalio/scripts/principles.py`).

## 1. UserPromptSubmit — automatic "another one of those" detection

Greps the journal against every prompt and injects any matching principles
into context. Claude then sees your past rules without you asking.

`hooks/match_prompt.py` (in this folder) reads the hook JSON from stdin,
runs `principles.py match` on the prompt text, and prints matches to stdout —
which Claude Code adds to context.

Add to `~/.claude/settings.json`:

```json
{
  "hooks": {
    "UserPromptSubmit": [
      {
        "hooks": [
          {
            "type": "command",
            "command": "python3 ~/.claude/skills/decide-it-like-dalio/hooks/match_prompt.py"
          }
        ]
      }
    ]
  }
}
```

Notes:
- The matcher is deliberately dumb (keyword overlap, score ≥ 2) to keep noise
  low. Tune `MIN_SCORE` in the script.
- Exit code 0 with stdout = inject context. Empty stdout = silent no-op.

## 2. Stop hook — reflection nudge

After a session ends, checks whether the transcript was substantial and, if
so, emits a reminder that a principle may be worth extracting. This is the
"Pain + Reflection" loop made automatic.

```json
{
  "hooks": {
    "Stop": [
      {
        "hooks": [
          {
            "type": "command",
            "command": "python3 ~/.claude/skills/decide-it-like-dalio/hooks/reflect_nudge.py"
          }
        ]
      }
    ]
  }
}
```

`hooks/reflect_nudge.py` uses the Stop hook's `decision: "block"` mechanism
with a reason, which prompts Claude to ask one closing question: "worth
logging a principle from this?" It only fires when the session touched
decision-flavored keywords, and never more than once per session
(`stop_hook_active` guard).

## 3. (Suggested, not included) Weekly review

A plain cron entry, no Claude needed:

```
0 9 * * MON python3 ~/.claude/skills/decide-it-like-dalio/scripts/principles.py review --days 30
```

Pipe it into whatever lands in front of you Monday morning (email, Teams
webhook, a file your dashboard reads).
