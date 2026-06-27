#!/usr/bin/env python3
"""principles.py — a tiny JSONL journal of decision principles (Dalio-style).

Storage: $PRINCIPLES_HOME/journal.jsonl (default ~/.principles/journal.jsonl)
Each line is a JSON object:
  {id, created, name, when, rule, because, confidence, invalidates_if, tags}

Commands:
  add      Log a new principle card
  match    Keyword-match past principles against a new situation
  list     Show all principles, newest first
  review   Show provisional principles older than N days (default 30)
  promote  Bump a principle's confidence by id
  kill     Mark a principle invalidated (kept in file, excluded from match)
  stats    Counts by confidence and tag
"""
import argparse, json, os, re, sys, uuid
from datetime import datetime, timezone
from pathlib import Path

HOME = Path(os.environ.get("PRINCIPLES_HOME", Path.home() / ".principles"))
JOURNAL = HOME / "journal.jsonl"
LEVELS = ["provisional", "tested-once", "battle-tested"]


def _load():
    if not JOURNAL.exists():
        return []
    out = []
    for line in JOURNAL.read_text().splitlines():
        line = line.strip()
        if line:
            try:
                out.append(json.loads(line))
            except json.JSONDecodeError:
                print(f"warning: skipping malformed line", file=sys.stderr)
    return out


def _append(rec):
    HOME.mkdir(parents=True, exist_ok=True)
    with JOURNAL.open("a") as f:
        f.write(json.dumps(rec, ensure_ascii=False) + "\n")


def _rewrite(records):
    HOME.mkdir(parents=True, exist_ok=True)
    tmp = JOURNAL.with_suffix(".tmp")
    with tmp.open("w") as f:
        for r in records:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    tmp.replace(JOURNAL)


def _fmt(r, score=None):
    head = f"[{r['id'][:8]}] {r['name']}  ({r['confidence']}, {r['created'][:10]})"
    if score is not None:
        head += f"  match={score}"
    body = (
        f"  WHEN: {r['when']}\n"
        f"  RULE: {r['rule']}\n"
        f"  BECAUSE: {r.get('because','')}\n"
        f"  INVALIDATES-IF: {r['invalidates_if']}"
    )
    if r.get("tags"):
        body += f"\n  TAGS: {', '.join(r['tags'])}"
    if r.get("killed"):
        head = "[KILLED] " + head
    return head + "\n" + body


def cmd_add(a):
    rec = {
        "id": uuid.uuid4().hex,
        "created": datetime.now(timezone.utc).isoformat(),
        "name": a.name,
        "when": a.when,
        "rule": a.rule,
        "because": a.because or "",
        "confidence": a.confidence,
        "invalidates_if": a.invalidates_if,
        "tags": [t.strip() for t in (a.tags or "").split(",") if t.strip()],
    }
    _append(rec)
    print(f"logged {rec['id'][:8]}: {rec['name']}")


def _tokens(text):
    return set(re.findall(r"[a-z0-9]{3,}", text.lower()))


def cmd_match(a):
    query = _tokens(a.keywords)
    if not query:
        sys.exit("no usable keywords")
    scored = []
    for r in _load():
        if r.get("killed"):
            continue
        hay = _tokens(" ".join([r["name"], r["when"], r["rule"],
                                r.get("because", ""), " ".join(r.get("tags", []))]))
        score = len(query & hay)
        if score > 0:
            scored.append((score, r))
    scored.sort(key=lambda x: (-x[0], x[1]["created"]))
    if not scored:
        print("no matching principles — this may genuinely be a new one")
        return
    for score, r in scored[: a.top]:
        print(_fmt(r, score) + "\n")


def cmd_list(a):
    recs = sorted(_load(), key=lambda r: r["created"], reverse=True)
    if not recs:
        print("journal is empty")
    for r in recs:
        print(_fmt(r) + "\n")


def cmd_review(a):
    now = datetime.now(timezone.utc)
    stale = []
    for r in _load():
        if r.get("killed") or r["confidence"] != "provisional":
            continue
        age = (now - datetime.fromisoformat(r["created"])).days
        if age >= a.days:
            stale.append((age, r))
    if not stale:
        print(f"no provisional principles older than {a.days} days")
        return
    print(f"{len(stale)} provisional principle(s) due for review — promote, refine, or kill:\n")
    for age, r in sorted(stale, reverse=True):
        print(f"({age}d old)\n" + _fmt(r) + "\n")


def _set(a, mutate):
    recs = _load()
    hits = [r for r in recs if r["id"].startswith(a.id)]
    if len(hits) != 1:
        sys.exit(f"id prefix '{a.id}' matched {len(hits)} records; need exactly 1")
    mutate(hits[0])
    _rewrite(recs)
    print(_fmt(hits[0]))


def cmd_promote(a):
    def up(r):
        i = LEVELS.index(r["confidence"])
        r["confidence"] = LEVELS[min(i + 1, len(LEVELS) - 1)]
    _set(a, up)


def cmd_kill(a):
    def k(r):
        r["killed"] = True
        r["killed_reason"] = a.reason or ""
        r["killed_at"] = datetime.now(timezone.utc).isoformat()
    _set(a, k)


def cmd_stats(a):
    recs = _load()
    live = [r for r in recs if not r.get("killed")]
    by_conf, by_tag = {}, {}
    for r in live:
        by_conf[r["confidence"]] = by_conf.get(r["confidence"], 0) + 1
        for t in r.get("tags", []):
            by_tag[t] = by_tag.get(t, 0) + 1
    print(f"total: {len(recs)}  live: {len(live)}  killed: {len(recs)-len(live)}")
    print("by confidence:", json.dumps(by_conf))
    print("by tag:", json.dumps(by_tag))


def main():
    p = argparse.ArgumentParser(description=__doc__,
                                formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)

    s = sub.add_parser("add", help="log a principle card")
    s.add_argument("--name", required=True)
    s.add_argument("--when", required=True, help="the 'another one of those' pattern")
    s.add_argument("--rule", required=True, help="IF ... THEN ...")
    s.add_argument("--because", help="causal mechanism")
    s.add_argument("--invalidates-if", required=True, dest="invalidates_if")
    s.add_argument("--confidence", choices=LEVELS, default="provisional")
    s.add_argument("--tags", help="comma-separated")
    s.set_defaults(fn=cmd_add)

    s = sub.add_parser("match", help="keyword-match past principles")
    s.add_argument("keywords")
    s.add_argument("--top", type=int, default=5)
    s.set_defaults(fn=cmd_match)

    s = sub.add_parser("list", help="all principles, newest first")
    s.set_defaults(fn=cmd_list)

    s = sub.add_parser("review", help="stale provisional principles")
    s.add_argument("--days", type=int, default=30)
    s.set_defaults(fn=cmd_review)

    s = sub.add_parser("promote", help="bump confidence one level")
    s.add_argument("id", help="id or unique prefix")
    s.set_defaults(fn=cmd_promote)

    s = sub.add_parser("kill", help="mark a principle invalidated")
    s.add_argument("id", help="id or unique prefix")
    s.add_argument("--reason")
    s.set_defaults(fn=cmd_kill)

    s = sub.add_parser("stats", help="counts by confidence and tag")
    s.set_defaults(fn=cmd_stats)

    args = p.parse_args()
    args.fn(args)


if __name__ == "__main__":
    main()
