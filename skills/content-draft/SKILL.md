---
name: content-draft
description: Stage 4 (AI). Draft customer-facing enablement content (battlecards, how-we-sell pages, quick guides) from the approved research, brief and content plan. Use only after the human has approved the brief and content plan.
---

# Content draft

Write the pages listed in the content plan. Do not add pages, change the reader or change the angle. If something in the plan seems wrong, note it under "Questions for the human" and keep going with the plan as written.

## Inputs
- `research/customer_research.md` and `research/sources.md`: facts and the customer's own wording
- `docs/brief.md`: the human's decisions (reader, goal, angle, tone, scope)
- `docs/content_plan.md`: page list, one goal per page, and the template for each page

## Steps
1. Follow the template for each page in the content plan. Use the default formats below only if the plan gives none.
2. Lead with what the reader should do or say, not with background.
3. Match the tone in the brief. Use the customer's plan and feature names exactly. Use their wording as a guide, don't paste their slogans.
4. Only state facts found in the research or sources. Anything else gets `[VERIFY]` inline.
5. Write for scanning: short headings, one idea per paragraph, concrete examples over adjectives.
6. Structure only. Layout and visual design belong to the human at Final design.

## Default formats (only when the plan has no template)
- **Battlecard:** when it comes up / how we're different (max 3 points, each with proof) / where they win / what to ask / one-line answer to the top objection.
- **How we sell:** who buys, the trigger, the pitch in two sentences, plans and who each is for, the path from free to paid.
- **Quick guide:** one task, 3-6 steps, a screenshot placeholder per step, a "you're done when..." line.

## Rules
- Self-contained: the reader can't stop to check facts mid-task. Every answer they need is on the page. Never write "check", "look up", "see the source" or "say what the page shows" as an instruction; write the actual answer. Sources go in "Claims used", not in the reader's way.
- Lines the reader says out loud are exact words, nothing else. Put coaching for the reader ("ask them…", "don't argue…") in its own labeled line, written as the exact question or move. For objections: **Say:** exact words, **Ask:** exact question (optional), **Proof:** source.
- No inferences. State only what a source says, or what the prospect just said. No "likely", "probably", "may", "a good chance", and no filling the gap after a fact ("so that stays manual", "those come with paid plans"). If the conclusion isn't in a source, leave it out or turn it into a question for the prospect.
- Every question the reader is told to ask comes with the likely answer and what to say next.
- Every "don't say" comes with what to say instead.
- Never say a competitor lacks something. Write "not found on their pages as of <date>".
- Date every price and plan detail: "(as of <date>)".
- Never invent numbers, customer names, quotes or features.
- Respect the brief's out-of-scope list. If a reader would need it, write "Hand off to <team>".
- No filler openings, no stacked adjectives, no claims without a source.
- Adapt to the industry type in the research. Regulated customers (healthcare, fintech) get more caution than a SaaS startup.

## Output
For each page, write `drafts/<page-name>.md` ending with:
- **Claims used:** each factual claim, with the `sources.md` URL it came from
- **Questions for the human**

## Done when
Every page in the plan has a draft, every claim is in "Claims used" or tagged `[VERIFY]`, and nothing outside the brief's scope appears.
