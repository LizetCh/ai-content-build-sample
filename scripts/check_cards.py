"""Automatic quality check for battlecard drafts. Runs before rendering.

Usage: python3 scripts/check_cards.py     (exit code 1 if any card fails)
Writes the report to drafts/quality-report.md. Standard library only.

Checks per card:
  1. Numbers traced   every $ amount and "50M+"-style count on the card appears in research/
  2. Sources exist    every URL in "Claims used" is logged in research/sources.md
  3. Proof on every objection
  4. Sayable          each talk track fits ~20 seconds out loud (55 words or fewer)
  5. Every question to ask has an 'If they say' follow-up
  6. Self-contained: no line sends the rep to check or look something up
  7. Say lines are exact words: no coaching for the rep inside them
  8. No inferences: no hedge words (likely, probably, may...)
  9. Brand voice: average sentence length, reading grade, and Calendly's own terms (invitees, event types, seats)
 10. No banned phrases outside "Don't say" (slop words, and "they don't have"-style claims)
"""
import re, sys, pathlib, datetime

ROOT = pathlib.Path(__file__).resolve().parent.parent
RESEARCH = (ROOT / "research" / "customer_research.md").read_text() + (ROOT / "research" / "sources.md").read_text()
SOURCES = (ROOT / "research" / "sources.md").read_text()
MAX_WORDS = 55
COACHING = ["then ask", "ask what", "ask how", "ask who", "ask which", "ask them", "don't argue", "don't pitch", "don't fight", "find out", "worth making", "that's where the conversation", "steer them", "the rep"]
# Brand voice, from the brief ("plain, friendly and short") and Calendly's own wording in research/.
MAX_AVG_SENTENCE = 18      # words per sentence, averaged over everything the rep says
MAX_GRADE = 8.0            # Flesch-Kincaid grade level
OFF_BRAND = {"attendee": "invitee", "guest": "invitee", "meeting type": "event type",
             "subscription tier": "plan", "license": "seat", "booking link page": "booking page"}
HEDGES = ["likely", "probably", "may", "might", "good chance", "presumably", "usually", "tend to"]
SENDS_AWAY = ["[verify", "so check", "check it", "check if", "check which", "look up", "look it up", "see the source", "page shows", "go to their"]
BANNED = ["seamless", "robust", "leverage", "unlock", "best-in-class", "game-changer", "world-class",
          "don't have", "doesn't have", "does not have", "has no ", "have no "]

def sections(md):
    card, rest = md.split("\n---", 1) if "\n---" in md else (md, "")
    card = re.sub(r"<!--.*?-->", "", card, flags=re.S)
    out, cur = {}, None
    for line in card.splitlines():
        if line.startswith("## "):
            cur = line[3:].strip(); out[cur] = []
        elif cur:
            out[cur].append(line)
    return out, rest

def syllables(word):
    w = re.sub(r"[^a-z]", "", word.lower())
    if not w:
        return 0
    groups = re.findall(r"[aeiouy]+", w)
    n = len(groups) - (1 if w.endswith("e") and len(groups) > 1 and not w.endswith("le") else 0)
    return max(1, n)

def voice(text):
    sentences = [x for x in re.split(r"(?<=[.?!])\s+", text.strip()) if x.split()]
    words = re.findall(r"[A-Za-z][A-Za-z'.-]*", text)
    if not sentences or not words:
        return 0, 0
    avg = len(words) / len(sentences)
    grade = 0.39 * avg + 11.8 * sum(syllables(w) for w in words) / len(words) - 15.59
    return avg, grade

def check(path):
    s, rest = sections(path.read_text())
    results = []

    card_text = "\n".join(l for k, v in s.items() if k != "Don't say" for l in v)
    card_text_all = "\n".join(l for v in s.values() for l in v)
    figures = set(re.findall(r"\$\d+(?:\.\d+)?|\b\d+M\+", card_text))
    missing = sorted(f for f in figures if f not in RESEARCH)
    results.append(("Numbers traced to research", not missing, f"{len(figures)} figures" + (f"; missing: {', '.join(missing)}" if missing else "")))

    urls = set(re.findall(r"https?://[^\s|,)]+", rest.split("## Human decisions")[0]))
    unlogged = sorted(u for u in urls if u.rstrip("/") not in SOURCES)
    results.append(("Sources logged in sources.md", bool(urls) and not unlogged, f"{len(urls)} URLs" + (f"; not logged: {', '.join(unlogged)}" if unlogged else "")))

    obj = "\n".join(s.get("Objections", []))
    n_obj = obj.count("### ")
    n_proof = obj.count("**Proof:**")
    results.append(("Proof on every objection", n_obj > 0 and n_obj == n_proof, f"{n_proof}/{n_obj} objections"))

    tracks = [" ".join(s.get("Quick dismiss", []))] + [l[len("**Say:**"):] for l in s.get("Objections", []) if l.startswith("**Say:**")]
    tracks += [l.split(":**", 1)[1] for l in s.get("Questions to ask", []) if l.strip().startswith("**If")]
    tracks += [l[len("**Ask:**"):] for l in s.get("Objections", []) if l.startswith("**Ask:**")]
    qs = [l for l in s.get("Questions to ask", []) if l.startswith("- ")]
    answered = [l for l in s.get("Questions to ask", []) if l.strip().startswith("**If")]
    results.append(("Every question has a follow-up", bool(qs) and len(qs) == len(answered), f"{len(answered)}/{len(qs)} questions"))
    long_ = [len(t.split()) for t in tracks if len(t.split()) > MAX_WORDS]
    results.append(("Sayable in ~20 seconds", not long_, f"longest {max(len(t.split()) for t in tracks)} words (max {MAX_WORDS})"))

    sends_away = sorted({p for p in SENDS_AWAY if p in card_text_all.lower()})
    results.append(("Self-contained (no 'go check' lines)", not sends_away, "none" if not sends_away else ", ".join(sends_away)))

    say_lines = [" ".join(s.get("Quick dismiss", []))] + [l for l in s.get("Objections", []) if l.startswith("**Say:**")]
    coaching = sorted({c for c in COACHING for l in say_lines if c in l.lower()})
    results.append(("Say lines are exact words (no coaching)", not coaching, "none" if not coaching else ", ".join(coaching)))

    spoken = " ".join([" ".join(s.get("Quick dismiss", []))]
                      + [l.split(":**", 1)[1] for l in s.get("Objections", []) if l.startswith(("**Say:**", "**Ask:**"))]
                      + [l.lstrip("- ").split(":**", 1)[-1] for l in s.get("Questions to ask", [])])
    avg, grade = voice(spoken)
    off = sorted({f"{k} (use {v})" for k, v in OFF_BRAND.items() if re.search(r"\b" + k + r"s?\b", card_text_all.lower())})
    ok_voice = avg <= MAX_AVG_SENTENCE and grade <= MAX_GRADE and not off
    results.append(("Brand voice (plain, short, Calendly's terms)", ok_voice,
                    f"avg sentence {avg:.1f} words (max {MAX_AVG_SENTENCE}), reading grade {grade:.1f} (max {MAX_GRADE:.0f})"
                    + (f"; off-brand terms: {', '.join(off)}" if off else "; Calendly terms OK")))

    hedges = sorted({h.strip() for h in HEDGES if re.search(r"\b" + re.escape(h.strip()) + r"\b", card_text_all.lower())})
    results.append(("No inferences (hedge words)", not hedges, "none" if not hedges else ", ".join(hedges)))

    hits = sorted({b.strip() for b in BANNED if b in card_text.lower()})
    results.append(("No banned phrases", not hits, "none" if not hits else ", ".join(hits)))
    return results

if __name__ == "__main__":
    lines = [f"# Quality report", f"Run: {datetime.date.today()}  ·  script: scripts/check_cards.py", ""]
    all_pass = True
    for p in sorted((ROOT / "drafts").glob("battlecard-*.md")):
        r = check(p)
        score = sum(ok for _, ok, _ in r)
        ok = score == len(r)
        all_pass &= ok
        lines += [f"## {p.stem}: {'PASS' if ok else 'FAIL'} ({score}/{len(r)})", ""]
        lines += [f"- {'✅' if ok_ else '❌'} {name}: {detail}" for name, ok_, detail in r] + [""]
    report = "\n".join(lines)
    (ROOT / "drafts" / "quality-report.md").write_text(report)
    print(report)
    sys.exit(0 if all_pass else 1)
