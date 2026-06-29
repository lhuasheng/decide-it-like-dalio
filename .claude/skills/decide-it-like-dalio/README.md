# How `decide-it-like-dalio` Works — A Top-Down Tour

*Written fast.ai style: you'll see the thing working first, then we drill into each part. Read top to bottom, stop whenever you've learned enough.*

---

## 1. The demo (what you'd actually experience)

You're in a Claude Code session. You type:

> "Should I rewrite the billing service in Rust or just patch the Python one?"

Before Claude even answers, a line of context quietly appears, pulled from your own past notes:

```
<past-principles>
- Don't rewrite under deadline: WHEN tempted to rewrite a working system | RULE IF it still works AND there's a deadline THEN patch, don't rewrite | confidence=battle-tested
</past-principles>
```

Claude opens with *"You've seen this one before — on March 2nd you wrote this rule. Does it still hold?"* You work the decision, and at the end Claude hands you a **Principle Card** and offers to save it. When the session ends, if you'd been chewing on a real decision, Claude asks once: *"Worth logging a principle from this?"* And next month, when you start a session, any rule you marked "provisional" and never revisited gets surfaced: *"This one's 34 days old — promote it, fix it, or kill it."*

**That's the whole product.** Three moments — recall, capture, review — wrapped around a tiny text file. Nothing here is magic; it's about 600 lines of plain Python and one Markdown instruction sheet.

---

## 2. The whole thing in one sentence

> `decide-it-like-dalio` is a decision-coaching skill where a **Markdown playbook** tells Claude how to run Dalio's protocols, a **CLI** reads and writes decision rules to a **plain-text journal**, and **three lifecycle hooks** make recall, capture, and review happen automatically.

---

## 3. The top-down map

The system has four layers. Here's each one and the file to open first:

| What it does | Open first |
|---|---|
| **The playbook** — tells Claude *how to think* (protocols, the Principle Card format) | `SKILL.md` |
| **The hooks** — wire the journal into Claude Code's lifecycle so it works without being asked | `hooks/*.py` + `.claude/settings.json` |
| **The CLI** — the hands: reads/writes/queries the journal | `scripts/principles.py` |
| **The journal** — the database: one JSON object per line | `~/.principles/journal.jsonl` |

Two things to notice:

- **The journal is the center of gravity.** Everything else exists to read from or write to that one file. It's not SQLite, not a service — it's a text file you can `cat`, `grep`, edit, or delete by hand. That's deliberate: it's *yours*, and it's greppable.
- **`SKILL.md` is documentation that runs.** It's not a README for humans — it's the prompt Claude loads when the skill triggers. The "code" of the thinking lives there; the Python just persists the output.

---

## 4. One complete interaction, end to end

Trace a single principle from birth to reuse. Six steps:

1. **You finish a decision.** Claude drafts a Principle Card and calls `scripts/principles.py add --name ... --when ... --rule ... --invalidates-if ...`.
2. **`cmd_add`** ([principles.py:72](scripts/principles.py)) stamps it with a UUID and a UTC timestamp and **appends one line** to `journal.jsonl`. Append-only — old lines are never touched.
3. **Days later**, you start a new session. The **SessionStart hook** (`review_surface.py`) reads the journal, finds nothing stale yet, stays silent.
4. **You ask a related question.** The **UserPromptSubmit hook** (`match_prompt.py`) tokenizes your prompt, scores it against every stored rule by word overlap, and injects the best matches as `<past-principles>` context.
5. **Claude surfaces the rule** and asks whether it still holds. You confirm it — Claude runs `principles.py promote <id>`, bumping it `provisional → tested-once`.
6. **A month passes** without you revisiting it. Now the SessionStart hook *does* fire, listing it as stale: promote, refine, or kill.

> **The analogy:** the journal is a **lab notebook**. `principles.py` is the **pen**. The three hooks are a **diligent lab assistant** who hands you the relevant past page when you start an experiment (match), asks "did you write down what you learned?" before you leave (reflect), and every morning flags pages you scribbled but never finalized (review).

---

## 5. Part by part

### Part A — The journal (the database)

**File:** `~/.principles/journal.jsonl` (location overridable via the `PRINCIPLES_HOME` env var).

Not a real "database" — it's **JSON Lines**: one independent JSON object per line. Each line is one principle:

```json
{"id": "d2db37f7...", "created": "2026-06-27T...", "name": "Correct files aren't active files",
 "when": "installing a tool with hooks", "rule": "IF a component only runs when the harness invokes it THEN verify it's registered",
 "because": "a perfect script is dormant until something calls it", "confidence": "provisional",
 "invalidates_if": "setup auto-activates files on drop", "tags": ["setup", "hooks"]}
```

Why JSONL and not SQLite? Three reasons: you can read it with your eyes, `grep` it from a terminal, and a corrupted line costs you one record instead of the whole file. The two functions that touch it, `_append` and `_rewrite` ([principles.py:40](scripts/principles.py)), are the only writers — and `_rewrite` writes to a `.tmp` file then atomically `replace()`s it, so a crash mid-write can't leave you with a half-file.

> *Simplification named:* there's no locking. If two processes wrote at the exact same millisecond you could interleave lines. For a single human's decision journal, that never happens — ignore it until this becomes multi-user.

### Part B — `scripts/principles.py` (the CLI / the hands)

**Open first:** `scripts/principles.py` (~220 lines). **One sentence:** a single-file argparse CLI with seven subcommands that read and write the journal.

The structure is dead simple — each subcommand is one `cmd_*` function:

| Command | Function | What it does |
|---|---|---|
| `add` | `cmd_add` | Build a record, append one line. The only required-by-design field is `--invalidates-if` — a rule that can't be proven wrong is a slogan, not a principle. |
| `match "<text>"` | `cmd_match` | The recall engine (see below). |
| `list` | `cmd_list` | Print all records, newest first. |
| `review` | `cmd_review` | Show `provisional` rules older than N days (default 30). |
| `promote <id>` | `cmd_promote` | Bump confidence one level: `provisional → tested-once → battle-tested`. |
| `kill <id>` | `cmd_kill` | Mark a rule dead (kept in the file, excluded from matching). |
| `stats` | `cmd_stats` | Counts by confidence and tag. |

**The two functions worth reading:**

- **`_tokens`** ([principles.py:88](scripts/principles.py)) — `set(re.findall(r"[a-z0-9]{3,}", text.lower()))`. That's the entire "search engine": lowercase the text, grab every word of 3+ characters, dedupe into a set. No stemming, no embeddings.
- **`cmd_match`** ([principles.py:92](scripts/principles.py)) — for each live record, score = size of the set-intersection between your query's tokens and the record's tokens. Sort by score, print the top few. **Keyword overlap, nothing cleverer.**

Why so dumb? Because a smart matcher that occasionally surfaces the *wrong* principle is worse than a dumb one that stays quiet — false recalls erode trust. The bar to clear is "obvious keyword overlap," and that's exactly what this does.

> *Simplification named:* `promote`/`kill` find records by **id prefix** and bail unless exactly one matches ([principles.py:138](scripts/principles.py)). So you type the first 8 characters, not a 32-char UUID. Safe because collisions in 8 hex chars are astronomically unlikely for a personal journal.

### Part C — The three hooks (the lab assistant)

All three live in `hooks/`, all three are tiny, and all three follow the same shape: **read JSON from stdin → maybe print to stdout → exit.** Whatever they print, Claude Code injects into the conversation as context. Print nothing = silent no-op. That's the whole hook contract.

**1. `match_prompt.py` — `UserPromptSubmit` (recall).**
Runs on *every* prompt you send. Reads `{"prompt": "..."}` from stdin, tokenizes it (same trick as the CLI), scores against the journal, and if anything clears `MIN_SCORE = 2` it prints a `<past-principles>` block. The score threshold is the noise dial — raise it for fewer, more certain recalls.

**2. `review_surface.py` — `SessionStart` (spring cleaning).**
Runs once when a session begins. Finds `provisional` principles older than `REVIEW_DAYS` (default 30) and prints them as `<stale-principles>`. This is what makes the journal's `review` capability *actually fire* — the CLI could always list stale rules, but nothing called it until this hook tied it to the session lifecycle. (That's the very principle that got logged while building this: *correct files aren't active files until something invokes them.*)

**3. `reflect_nudge.py` — `Stop` (did you learn anything?).**
Runs when Claude finishes responding. It only speaks up if the session was **substantial** (transcript > 8000 chars) **and** decision-flavored (a regex matches words like `decid*`, `post-mortem`, `mistake`, `root cause`). When it fires, it returns `{"decision": "block", "reason": "..."}` — `block` is the Stop hook's way of saying "don't end yet, do this first," and the reason tells Claude to ask whether a principle is worth logging.

This one has the most careful logic, because firing too often is annoying. **Two guards stack:**
- `stop_hook_active` — prevents an immediate re-block loop within one continuation.
- A **session marker** ([reflect_nudge.py:30](hooks/reflect_nudge.py)) — a cache file named by a SHA-1 of the `session_id`, written to a temp dir the first time it nudges. On every later Stop in that same session, the marker exists, so it stays silent. Result: **at most one nudge per session.** If the cache can't be written, it degrades to per-Stop behavior instead of crashing — a hook should never take down your session.

> *Simplification named:* the session markers are never garbage-collected; they're tiny zero-byte files in your OS temp dir and get swept on reboot. Ignore unless you somehow run millions of sessions between reboots.

### Part D — `.claude/settings.json` (the wiring)

The hooks are just files until something *registers* them. This is where that happens — it maps each hook script to a lifecycle event:

```json
{ "hooks": {
    "SessionStart":     [{ "hooks": [{ "type": "command", "command": "python3 .claude/skills/decide-it-like-dalio/hooks/review_surface.py" }] }],
    "UserPromptSubmit": [{ "hooks": [{ "type": "command", "command": "python3 .../match_prompt.py" }] }],
    "Stop":             [{ "hooks": [{ "type": "command", "command": "python3 .../reflect_nudge.py" }] }] } }
```

Open this file to change *when* things fire, or to disable a hook (delete its block). Without this file, you still have a working skill and CLI — you just lose the ambient automation.

### Part E — `SKILL.md` & `references/dalio-core.md` (the brain)

`SKILL.md` is the playbook Claude loads when the skill triggers: Step 0 (classify the situation), the four protocols (Decision, Five-Step Process, Believability-weighted disagreement, Pain+Reflection), and the mandatory Principle Card output format. `references/dalio-core.md` is the deeper bench reference (the two barriers, believability assessment, root-vs-proximate cause) — loaded only when a protocol needs more depth, a pattern called *progressive disclosure*. **No Python here** — this is the thinking; the code just remembers the conclusions.

---

## 6. What's deliberately left out (safe to ignore for now)

- **Concurrency / locking** — single-writer assumption; ignore until multi-user.
- **Smart search** — keyword overlap only; ignore unless recall quality becomes a real complaint, then consider embeddings.
- **Marker cleanup** — temp files self-clear on reboot; ignore.
- **`argument-hint` frontmatter** — stripped by the packager; re-add by hand only if your environment uses slash-command arg hints.
- **`confidence` as a number** — it's three named string levels, not a score; ignore unless you want finer gradations.

---

## 7. What to try next

The journal is empty right now. Create your first principle and watch the recall engine find it:

```bash
SK=".claude/skills/decide-it-like-dalio"

# 1. Log a principle
python3 $SK/scripts/principles.py add \
  --name "Test the thing you shipped" \
  --when "after wiring any automation" \
  --rule "IF you registered a hook THEN trigger it once before trusting it" \
  --invalidates-if "the platform shows hook status without running it" \
  --tags "testing,hooks"

# 2. Watch match find it from a loosely-worded query
python3 $SK/scripts/principles.py match "did my new hook actually run"
```

Once that works, the best file to read next is **`scripts/principles.py`** — it's the whole data layer in ~220 readable lines, and every hook is just a thin wrapper around the same two ideas (`_tokens` and the journal). Read `cmd_match` and you've understood 80% of the system.
