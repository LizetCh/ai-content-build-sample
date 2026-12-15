---
name: quality-review
description: Stage 5 (AI). Review drafted customer-facing content against the research, the brief and a no-AI-slop checklist, and return line-level fixes. Use after content-draft and before the human's final design pass, in a fresh session that did not write the draft.
---

# Quality review

Review each file in `drafts/` against `research/customer_research.md`, `research/sources.md`, `docs/brief.md` and `docs/content_plan.md`. Run in a fresh session with only these files, not the session that wrote the draft. Do not rewrite. Give feedback the human can accept or reject in seconds.

## Checks
1. **Accuracy.** Every number, price, plan name and feature appears in the research or sources. Check each line of "Claims used". List every `[VERIFY]` tag and every claim with no source.
2. **Brief compliance.** Does the draft follow the brief's reader, goal, angle and tone? Flag anything out of scope, and any claim the angle rules out.
3. **Competitor claims.** Flag any "they don't have X" not written as "not found on their pages as of <date>". Flag undated prices.
4. **Customer voice.** Does it read like the customer's own team wrote it? Flag vendor-sounding lines.
5. **Specificity.** Flag sentences that could describe any company.
6. **Slop patterns.** Filler openers, "seamless / robust / leverage / unlock", lists of three adjectives, empty conclusions, repeated sentence shapes.
7. **Self-contained.** Flag any line that sends the reader to check, look up or verify something mid-task, any question without a follow-up, and any "don't say" without what to say instead.
8. **No inferences.** Flag any sentence that goes past its source: hedges ("likely", "may", "probably") and conclusions added after a fact. Suggest cutting it or turning it into a question.
9. **Sayable as written.** Flag any line meant to be read aloud that contains instructions to the reader ("ask…", "then…", "don't argue…").
10. **Usefulness and scanning.** Can the reader act after one read? Does the page meet its goal from the content plan and fit its format?

## Output
Save to `drafts/<page-name>.review.md`:
```
## Verdict: ship / fix then ship / rework
## Must fix (accuracy, brief, competitor claims)
- "<exact quote>" - problem - suggested fix
## Should fix (voice, specificity, slop)
## Nice to have
## Facts I could not verify
```

## Rules
- Quote the exact line you are criticizing.
- Maximum 10 items in "Must fix". If there are more, the verdict is rework.
- Never approve content. The human decides at Final design.

## Done when
Every draft has a review file and every claim has been checked or listed as unverified.
