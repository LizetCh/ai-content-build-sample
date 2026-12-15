# AI content build: competitor cards for Calendly's sales team

- **3 competitor cards for Calendly's sales reps, built with an AI workflow I designed: one skill per step, my decisions in between.**
- **Quality, measured: an AI review caught 16 issues in the first draft, a live fact-check caught 5 more problems, and all 3 cards now pass 10/10 automatic checks, including brand voice.**
- **Every fact is sourced to the companies' own pages. Nothing is invented, and every decision I made over the AI is logged.**

Calendly is a pretend customer; the research is real. Portfolio sample by Lizet Lopez, not affiliated with Calendly.

**See it live:** [lizetch.github.io/ai-content-build-sample/final/battlecards.html](https://lizetch.github.io/ai-content-build-sample/final/battlecards.html) (interactive: tabs, objections that open, copy buttons). Printable version: [`final/battlecards.pdf`](final/battlecards.pdf).

![The Cal.com card: strategy, stats, what you'll hear and what to say](docs/images/hero.png)

## The problem

A new Calendly sales rep keeps hearing "Cal.com is free", "Koalendar is cheaper" and "TidyCal is a one-time payment". They need the words to answer in the moment, without leaving the call and without saying something a prospect can disprove in one click.

## What I built

A six-stage workflow where AI does the research, drafting and review, and I make the decisions in between.

```mermaid
flowchart LR
    A[Research<br/>AI] --> B[Brief<br/>Me] --> C[Content plan<br/>Me] --> D[Draft<br/>AI] --> E[Quality review<br/>AI + script] --> F[Final design<br/>Me]
    classDef ai fill:#e3f2fd,stroke:#1e88e5,color:#000
    classDef human fill:#fff3e0,stroke:#fb8c00,color:#000
    class A,D,E ai
    class B,C,F human
```

| Stage | Who | Where |
|---|---|---|
| Research | AI skill | `skills/customer-research/`, output `research/` (sources log and screenshots) |
| Brief | Me | `docs/brief.md` |
| Content plan | Me | `docs/content_plan.md` |
| Draft | AI skill | `skills/content-draft/`, output `drafts/` |
| Quality review | AI skill in a fresh session, plus a script | `skills/quality-review/`, `scripts/check_cards.py` |
| Final design | Me, rendered by a script | `scripts/render_cards.py` → `final/battlecards.html` |

The template is reusable: a new competitor is one new draft and `python3 scripts/render_cards.py`.

## How I measured quality

1. **Every claim is sourced.** Each card ends with a "Claims used" table, and every URL is logged in `research/sources.md` with the date read and the exact facts taken. Prices come from screenshots of the competitors' own pricing pages.
2. **AI review by a separate agent.** It saw only the files, not the conversation that wrote them. First pass: all three cards "fix then ship", 16 must-fix items (unsourced lines, undated prices, my own arithmetic presented as fact). Reviews are in `drafts/v1/`.
3. **Automatic check, pass/fail.** `scripts/check_cards.py` runs ten checks per card: numbers traced to research, sources logged, proof on every objection, each talk track sayable in about 20 seconds, every question to ask has a follow-up, nothing sends the rep off to check a fact mid-call, no coaching mixed into the lines a rep reads aloud, no hedge words that signal an inference, brand voice, no banned phrases. Current result: 3/3 cards pass, 10/10 checks each ([`drafts/quality-report.md`](drafts/quality-report.md)). On its first run it caught two real issues: a user count written in a form the research didn't support, and a "has no..." claim that went further than the source.

## What I decided vs. what the AI did

- **v1 was a fact sheet; v2 is talk tracks.** After researching how reps actually use battlecards, I rebuilt the cards around what to say: a 20-second quick dismiss, objections with answers, questions to ask with what to say after the prospect answers, and a "don't say" list. v1 is kept in `drafts/v1/` and `final/v1/`.

| v1: a fact sheet | v2: what to say, then what to ask |
|---|---|
| <img src="docs/images/v1-calcom.png" width="380" alt="Version 1 of the Cal.com card"> | <img src="docs/images/v2-calcom.png" width="380" alt="Version 2 of the Cal.com card"> |

- **No invented strengths.** The AI's first angle claimed Calendly wins on AI and integrations. The sources showed Cal.com matches on CRM sync and has its own AI notes, and TidyCal has AI features too. AI stays a difference only on the Koalendar card, always with its price.
- **Checked AI search summaries against the source.** One summary said TidyCal's AI connection needs a paid plan; TidyCal's own help page says it's on every plan. The page wins.
- The full list, with what the AI did and why I changed it, is in [`docs/human-decisions.md`](docs/human-decisions.md).

## Findings for the discovery call

- **Ease of setup (not used).** Review sites suggest Calendly is faster to set up than Cal.com. The sources were review sites and competitor blogs, so it became a question for the customer, not a claim.
- **User count conflict.** Calendly's About page says "over 50 million people"; its newsroom says "more than 20 million users". The cards use the About page and the conflict is logged.
- **No win stories yet.** Real battlecards lead with customer proof ("Team X switched because..."). None are public, so none are invented. It's the first thing I'd ask the customer for.
- The full question list is in `research/customer_research.md`.

## Run it

```
python3 scripts/check_cards.py    # quality check, writes drafts/quality-report.md
python3 scripts/render_cards.py   # builds final/battlecards.html
```

## Next

- Build a new competitor card live (for example Microsoft Bookings) to show the time from research to a card that passes every check.

- Chain the stages with a runner that pauses at each "me" stage.
- Adapt the template per customer type: a regulated customer (healthcare, fintech) would need compliance wording the SaaS version leaves out.
