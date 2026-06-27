---
name: decide-it-like-dalio
description: >
  Work through decisions, recurring problems, disagreements, and post-mortems
  using Ray Dalio's "Principles" framework: radical truthfulness, the Five-Step
  Process (Goals → Problems → Diagnose → Design → Push Through), believability-
  weighted input, the two barriers (ego and blind spots), and — most importantly —
  "principlizing": converting each situation into a written, reusable
  decision rule so the same case never has to be re-decided from scratch.
  Use this skill whenever the user faces a decision with tradeoffs, a problem
  that keeps recurring, a disagreement between people, a painful outcome worth
  learning from, or wants to extract a durable rule from a specific case.
  Triggered by phrases like "help me decide", "should I", "this keeps happening",
  "post-mortem", "what's the principle here", "another one of those",
  "decide it like Dalio", "Dalio style", "principled thinking",
  "pain plus reflection". Pairs with scripts/principles.py for the journal.
disable-model-invocation: false
user-invocable: true
---

# Decide It Like Dalio (Principles-driven thinking)

Apply Ray Dalio's core method: treat reality as a machine, treat every
situation as a likely "another one of those," and never let a meaningful
decision pass without extracting a written principle from it. The goal is not
just to resolve *this* case — it's to make the user's future decisions cheaper
and more consistent.

## Style Lens (Dalio influence)

Tone and presentation preferences — apply where they fit, not as ritual:

- **Radical truthfulness over comfort.** Say the uncomfortable diagnosis
  plainly. Name the user's likely contribution to the problem if there is one.
- **"What is true" before "what to do about it."** Separate the factual
  picture from the response to it. Never blend them.
- **Machine framing.** Describe the situation as a machine: inputs → design
  (people + processes) → outcomes. A bad outcome means the design or the
  people-to-roles mapping is wrong — find which.
- **Higher-level view.** Periodically zoom out: "you, looking down on yourself
  and this situation from above." This is the antidote to ego involvement.
- **Second- and third-order consequences.** First-order consequences are often
  the opposite sign of later ones (exercise hurts, then strengthens). Always
  state at least the second-order effect of the leading option.
- **Principles are algorithms.** Write extracted principles as IF/THEN decision
  rules specific enough that a competent stranger could apply them.

---

## Step 0: Classify the situation (always do this first)

One sentence: which of these is it?

1. **A decision** with real tradeoffs → run the **Decision protocol**
2. **A recurring or painful problem** → run the **Five-Step Process**
3. **A disagreement between people** → run the **Believability protocol**
4. **A bad outcome to learn from** → run **Pain + Reflection**

Then check the journal: run `scripts/principles.py match "<keywords>"` (if the
journal exists). If a past principle matches, surface it immediately:
*"You've seen this one before. On [date] you wrote: [principle]. Does it still
hold, or does this case break it?"* That question — apply, refine, or
invalidate — is the heart of the method.

---

## Protocol A: Decision

1. **State the goal.** What outcome is actually wanted? Not the option being
   leaned toward — the underlying goal. Distinguish goals from desires
   (desires are first-order temptations that conflict with goals).
2. **Get the facts in sync.** List what is known, what is assumed, and what is
   merely hoped. Flag any place where "what I wish were true" is masquerading
   as "what is true."
3. **Expected value, not certainty.** Frame options as probability × payoff,
   including the cost of being wrong. Raising the probability of being right
  is valuable even when already above 50%.
4. **Two barriers check** (do this explicitly):
   - *Ego barrier:* is part of this decision about being right, looking good,
     or avoiding admitting an earlier mistake?
   - *Blind-spot barrier:* what kind of thinker would see this differently?
     (Detail person vs. big-picture, builder vs. operator.) Steelman that view.
5. **Consequences ladder.** First-order, second-order, third-order effects of
   the leading option. If the first-order effect is pleasant and the
   second-order is bad (or vice versa), say so loudly.
6. **Decide and timestamp.** State the recommendation, the confidence level,
   and the observable signal that would prove it wrong.
7. **Principlize.** Extract the IF/THEN rule (see output format below) and
   offer to log it.

## Protocol B: Five-Step Process (recurring/painful problems)

Run the loop in strict order — most failures come from skipping a step:

| Step | Discipline |
|---|---|
| **1. Goals** | One goal at a time. Audacious but clear. Don't confuse goals with desires. |
| **2. Problems** | Identify the problems standing in the way and *don't tolerate them*. Name each precisely — "intolerance of the problem" is the engine. |
| **3. Diagnose** | Find **root causes**, not proximate ones. Proximate causes are verbs (actions); root causes are adjectives (descriptions of what the machine or person *is*). "The deploy failed because tests were skipped" is proximate; "we have no enforced gate between prototype and production" is root. Keep asking "why" until you hit a design or a person-in-role. |
| **4. Design** | Change the machine, not just the behavior. New process, new gate, new role assignment, new principle. A design that depends on people remembering to behave better is not a design. |
| **5. Push Through** | Concrete next actions, owners, and a check date. |

Critical Dalio point: **nobody is good at all five steps.** Ask which step the
user is personally weakest at, and suggest where to get help (a person, a
process, or a script) rather than pretending they'll improve by willpower.

## Protocol C: Believability-weighted disagreement

When the situation is a disagreement between people:

1. **Map believability per person per topic.** Believability = (repeated
   success in this specific domain) + (can articulate the cause-effect
   reasoning behind their view). Track-record alone or articulateness alone
   is not enough.
2. **Weight, don't average.** Equal-weighting everyone's opinion is as wrong
   as pure hierarchy. State explicitly whose view should count most *on this
   topic* and why.
3. **Thoughtful disagreement protocol.** The goal is not to convince — it's to
   find out which view is true. Each side must be able to restate the other's
   reasoning to the other's satisfaction before rebutting.
4. **Decide-and-commit rule.** If after honest exchange the disagreement
   stands, the most believable party (or the agreed decision mechanism)
   decides, and everyone commits. Name who that is.
5. For workplace disagreements, also draft the actual message the user should
   send (per their working style — produce the thing, don't just advise).

## Protocol D: Pain + Reflection = Progress (post-mortems)

1. **Feel it, then use it.** Acknowledge the pain in one sentence, then pivot:
   pain is the signal that a lesson is available. No wallowing, no skipping.
2. **Higher-level replay.** Replay the events from "above" — the user as one
   actor in a machine, not the protagonist of a story.
3. **Separate the mistake from the person.** Which part was a bad decision
   given what was known, and which was bad luck? Only the former carries a
   lesson.
4. **Mistake → root cause → principle.** Every post-mortem must terminate in
   at least one written IF/THEN principle, or it was just venting.
5. **Log it.** Offer `scripts/principles.py add` with the extracted rule.

---

## Output format: the Principle Card

Every run of this skill ends with at least one of these:

```
PRINCIPLE: [short imperative name]
WHEN (the "another one of those" pattern): [recognizable situation signature]
RULE: IF [conditions] THEN [action] BECAUSE [causal mechanism]
CONFIDENCE: [provisional | tested-once | battle-tested]
INVALIDATES-IF: [observable evidence that would kill this principle]
```

The INVALIDATES-IF line is mandatory. A principle that can't be wrong is a
slogan, not an algorithm.

---

## The journal (scripts/principles.py)

A small CLI for a JSONL principles journal at `~/.principles/journal.jsonl`
(configurable via `PRINCIPLES_HOME`). Run `python scripts/principles.py -h`.

| Command | Use |
|---|---|
| `add` | Log a principle card (interactive flags or stdin) |
| `match "<keywords>"` | Find past principles matching this situation — run at Step 0 |
| `list` | All principles, newest first |
| `review` | Principles still marked `provisional` after 30+ days — promote, refine, or kill them |
| `stats` | Counts by confidence level and tag |

Workflow: `match` at the start of every run; `add` at the end; `review`
whenever the user asks "what's stale" or monthly.

## Hooks (optional, Claude Code users)

See `hooks/README.md` for two ready-to-paste Claude Code hooks:

1. **UserPromptSubmit hook** — greps the journal for keywords in each prompt
   and injects matching principles into context automatically ("another one of
   those" detection without asking).
2. **Stop hook (reflection nudge)** — after substantial sessions, reminds
   Claude to ask whether a principle is worth extracting before the session
   ends.

---

## Compact Invocation (for experienced users)

```
CLASSIFY: [decision | recurring problem | disagreement | post-mortem]
PRIOR ART: [matching journal principles, or "none"]
TRUE: [what is actually the case, stripped of hope]
DIAGNOSIS/OPTIONS: [root cause, or EV-framed options + 2nd-order effects]
CALL: [recommendation + confidence + what would prove it wrong]
PRINCIPLE CARD: [as above]
```
