# Dalio Core Reference (read when a protocol needs more depth)

Condensed working notes on the concepts behind each protocol. Paraphrased and
reorganized for application, not quotation.

## Contents
1. The two barriers
2. Radical open-mindedness in practice
3. Believability: how to assess it
4. Root cause vs. proximate cause
5. People as machines: the attributes view
6. Decision-making mechanics
7. Common failure modes when applying this skill

---

## 1. The two barriers

The two biggest obstacles to good decisions are internal:

- **Ego barrier.** The deep-seated need to be right and to be seen as
  competent. Symptoms in conversation: defending an earlier position harder
  than the evidence warrants; framing questions as threats; sunk-cost
  attachment to one's own prior work. Counter-move: explicitly reframe from
  "am I right?" to "how do I find out what's true?"
- **Blind-spot barrier.** Everyone's way of thinking blocks certain
  perceptions — the big-picture thinker misses details, the linear thinker
  misses lateral options. Unlike ego, blind spots can't be fixed by trying
  harder; they require *other people* (or processes) that see differently.
  Counter-move: identify the thinking style the situation needs, and ask
  whether the user has it. If not, the design must route around it.

## 2. Radical open-mindedness in practice

Open-mindedness is not agreeableness. Operational tests:

- Can you state the strongest opposing view well enough that its holder would
  endorse your summary?
- Are you asking questions to learn, or making statements disguised as
  questions?
- Do you distinguish "I disagree" from "I don't understand"? (Most
  disagreements are the second one wearing the first one's clothes.)
- Closed-minded markers: getting angry when challenged; making statements
  rather than asking questions; blocking others from speaking; saying "I
  could be wrong, but..." and then not engaging with how.

## 3. Believability: how to assess it

A person is believable *on a topic* when both hold:

1. **Track record**: they have repeatedly and successfully done the thing
   (rough bar: ≥3 relevant successes), and
2. **Causal articulation**: they can explain the cause-effect chain behind
   their conclusion, not just assert it.

Implications:
- Believability is domain-specific. A brilliant architect may be a
  non-believable judge of go-to-market timing.
- Triangulate with at least two believable people on high-stakes calls; pay
  attention especially when believable people *disagree with each other* —
  that's where the real information is.
- Seniority is a weak proxy. Use it only when no better signal exists.

## 4. Root cause vs. proximate cause

- Proximate causes are **actions or inaction** ("we missed the train because
  we didn't check the schedule"). Fixing them prevents that exact replay only.
- Root causes are **standing properties** of the machine or the people
  ("we have no checklist habit"; "X is detail-blind and is in a
  detail-critical role"). They describe what something *is*, not what it did.
- Heuristic: keep asking "why" until the answer is uncomfortable and about
  design or people, not events. If the diagnosis doesn't sting at least a
  little, it probably stopped at a proximate cause.
- Diagnosing people: distinguish (a) didn't know, (b) knew but lacks the
  ability, (c) able but the incentives/design pushed them wrong. Each implies
  a different fix — training, role change, or redesign respectively.

## 5. People as machines: the attributes view

When a problem traces to a person-in-role mismatch:

- Describe the role's required attributes concretely (e.g. "sustained
  attention to repetitive detail", "tolerance for ambiguity", "willingness to
  deliver bad news upward").
- Describe the person's demonstrated attributes from evidence, not
  impressions.
- The gap is the diagnosis. The design options are: change the role, change
  the person in it, add a complementary person/process, or accept the gap
  knowingly with a guardrail.
- Do not design around "they'll try harder." Willpower-dependent designs fail
  on the worst day, which is exactly when they're needed.

## 6. Decision-making mechanics

- **Learning before deciding**: synthesize what's true first (the situation
  now, and how it's changing over time), only then decide.
- **Synthesize through time**: one data point means little; look at the
  trajectory. Distinguish "is it improving?" from "is it good enough?"
- **Navigate levels**: keep the conversation at the right altitude. Mixing
  the principle level ("should prototypes ever skip review?") with the case
  level ("should *this* prototype skip review?") creates false disagreements.
- **80/20 and the marginal value of information**: most of the picture comes
  from a few big factors. Identify them; resist polishing details on a
  decision whose big factors are already clear.
- **Expected value framing**: probability of being right × payoff − probability
  of being wrong × cost. A high-payoff bet can be rational at <50% odds; a
  cheap-to-check assumption should almost always be checked.

## 7. Common failure modes when applying this skill

- **Principle inflation.** Logging a "principle" after every minor task. Bar:
  would this rule change a real future decision? If not, don't log it.
- **Slogan principles.** Rules with no INVALIDATES-IF condition. Reject them
  at write time.
- **Radical-truthfulness-as-license.** Bluntness aimed at people rather than
  at the problem. The standard is truthful *and* in service of getting to the
  right answer, not catharsis.
- **Believability theater.** Citing the framework to dress up "the boss
  decides." If the weighting always lands on the same person regardless of
  domain, the weighting is fake.
- **Five-step skipping.** Jumping from problem (step 2) straight to design
  (step 4) without diagnosis. The fix feels productive and treats the wrong
  cause.
