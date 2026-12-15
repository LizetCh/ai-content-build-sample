# Review: battlecard-koalendar.md

Reviewed against research/customer_research.md, research/sources.md, docs/brief.md, docs/content_plan.md. The person who wrote the draft did not review it. Nothing here approves the page; the human decides at Final design.

## Verdict: fix then ship

## Must fix (accuracy, brief, competitor claims)
- "Your prospect's customers have likely booked through Calendly before. `[VERIFY: "likely" is our inference, not a measured number]`" - open [VERIFY] tag with no source. - Cut it, or turn it into Ask #1 (already there).
- "**Security questions:** hand off to `[VERIFY: name of the security or solutions team]`." - open [VERIFY] placeholder. - The human names the team.
- "Koalendar's own blog says it is "not built for AI task prioritization or automatic task planning."" - the quote is real, but it is about task planning in a Motion comparison, not meeting notes or scheduling assistants. Used as proof next to Notetaker and Callie, it suggests more than it says. A prospect who reads the blog will see the mismatch. - Replace it with the line the card already uses on line 30: "No AI notes or assistant found on Koalendar's pages as of Dec 15, 2026."
- ""Koalendar is cheaper. Calendly gives you a booking page your customers already know, plus AI that writes your meeting recaps."" - Notetaker comes only with Standard Plus / Teams Plus ($18 / $24 yearly), not Standard ($10) or Teams ($16). Without that, the one-liner hides the bigger price gap. The brief says "say all of this plainly". - "...plus AI meeting recaps on our Plus plans, from $18 a seat."

## Should fix (voice, specificity, slop)
- "**Free plan.** Both free plans cover one-to-one meetings only. ... Koalendar Free has no email reminders and no multiple durations. (as of Dec 15, 2026)" - it sits under "Where they win" but ends on a Koalendar weakness, so the rep can't tell whose point it is. No source says Calendly Free has email reminders either: sources.md lists "Email and SMS reminders" under Standard. A rep using this as a contrast could be wrong. - Make the bullet "Koalendar Free allows unlimited booking pages; Calendly Free allows one event type." Drop the last sentence, or move it to Where-we're-different only after confirming that Calendly Free has reminders.
- "Calendly reports "over 50 million people across 240+ countries."" - conflicts with the newsroom's 20M / 230+, and the About copy is from Oct 27, 2026. - Same decision as on the Cal.com card.
- "The prospect says "Koalendar does the same thing for less."" - the content plan's objection is "Koalendar is cheaper". This is fine, but "the same thing" invites a feature debate the card can only half-answer. - Optional: use the plan's wording.
- Questions for the human #3 says the AI price gap gets bigger. That is correct, but the card body never says so. - Add one line under Price: "Calendly AI (Plus plans) is $18 vs. Koalendar Premium $12.99."

## Nice to have
- Line 1 HTML comment "Goal (remove later)" - remove before ship.
- "(as of Dec 15, 2026)" appears 6 times. Put one date line under the title.
- Line 30 "Don't say they have none." - good. This is the right wording for a competitor gap.

## Facts I could not verify
- That Koalendar has no meeting AI at all: sources show only that none was found on their pages and blog (Dec 15, 2026).
- Calendly Free email reminders or multiple durations: not in sources, so no contrast is possible.
- "Your prospect's customers have likely booked through Calendly before": inference, tagged.
- Calendly user count: 50M (About) vs. 20M (newsroom). Unresolved.
- That a Koalendar "booking page" equals a Calendly "event type": not established. The draft already flags this to the human.

### Mechanical check (numbers, prices, percentages, plan names)
All found in customer_research.md or sources.md: $6.99, $12.99, $9.99, $16.99, $10, $12, $16, $20, $18, $24 (claims table), "over 50 million", "240+", Aug 2026, Dec 15 2026. Plan and product names: Free, Pro, Premium (Koalendar); Free, Standard, Teams, Standard Plus, Teams Plus, Notetaker, Callie (Calendly). Not found: none.
