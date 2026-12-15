# Review: battlecard-calcom.md

Reviewed against research/customer_research.md, research/sources.md, docs/brief.md, docs/content_plan.md. The person who wrote the draft did not review it. Nothing here approves the page; the human decides at Final design.

## Verdict: fix then ship

## Must fix (accuracy, brief, competitor claims)
- "Your prospect's customers have likely booked through Calendly before. `[VERIFY: "likely" is our inference, not a measured number]`" - open [VERIFY] tag. No source measures overlap. content_plan.md "Verify before drafting" also left this open. - Decide before shipping. Either cut the sentence or reword it as a question the rep asks: "Have your customers booked through Calendly before?" (this is already Ask #1).
- "**Security, SOC 2 or HIPAA questions:** hand off to `[VERIFY: name of the security or solutions team]`." - open [VERIFY] placeholder, and no source names a team. Security is out of scope in the brief, so the handoff line is the right idea. - The human fills in the team name, or the line becomes "hand off to your manager."
- "On Calendly, HubSpot starts on Standard and Salesforce on Teams. (as of Dec 15, 2026)" - only partly supported. sources.md puts HubSpot on Standard ("100+ integrations, including Hubspot", in-app upgrade screen). No sources.md row puts Salesforce on Teams: the Calendly pricing row names Salesforce only for Enterprise ("Route with Salesforce lookup"). The Teams/Salesforce link appears only in the customer_research.md offer table. Nothing says HubSpot is missing from Free, so "starts on" is also unsourced. - Check the pricing screenshot for Salesforce on Teams. Until then: "On Calendly, HubSpot is included from Standard. (as of Dec 15, 2026)"
- "**"Isn't Cal.com open source?"** The open-source version is now a separate project, Cal.diy, with the enterprise code removed. Cal.com itself points business buyers to Cal.com." - undated competitor claim, and sources.md says "No date found" for "now". The source does not say Cal.com itself is closed source. It only says github.com/calcom/cal.com now serves the Cal.diy fork. The repo, not "Cal.com itself", tells commercial users to use Cal.com. - "As of Dec 15, 2026, Cal.com's GitHub link opens Cal.diy, 'a fork of Cal.com with all enterprise/commercial code removed'. That repo tells commercial users to use Cal.com."
- "**AI.** Cal.com has its own AI notes (Cal.com Notes, marked "new" with a waitlist) and Cal.ai phone calls billed by credits." - undated competitor claim, and the only one in "Where they win" without a date. sources.md also says Cal.com Notes' "current availability is unconfirmed". - Add "(as of Dec 15, 2026)" and "availability unconfirmed".

## Should fix (voice, specificity, slop)
- "Calendly reports "over 50 million people across 240+ countries."" - this is Calendly's own figure, but it conflicts with Calendly's newsroom ("more than 20 million users across 230+ countries"). The About page copy is from Oct 27, 2026. A prospect who googles could find the other number. - Leave as is only if the human accepts the conflict. Otherwise use "tens of millions of people" until discovery question 6 is answered.
- Questions for the human #2: "Familiarity is inferred from the 20M-user figure." - the card uses 50M, not 20M. - Update the question to match the card.
- "A free plan for individuals with unlimited links and calendars..." - leaves out the most useful fact for "Cal.com is free": sources.md says Cal.com Free is "1 user". Round-robin and routing forms need Teams ($12 yearly / $16 monthly). - Add "for 1 user" to the pitch line, or add a Where-we're-different note: "Free is one person. Teams features cost $12-16 per user."
- "**Switching is easy.** They advertise a one-click import of Calendly events." - repeats the pitch line, and this copy has no date. - Cut it, or add "(as of Dec 15, 2026)". The source wording is "1-click", so quote that.
- "If price is the only thing that matters, Cal.com costs less." - the content plan's top objection is "Cal.com is free and open source". The answer covers price but not open source. - Optional add: "...and the open-source version is now a separate fork."

## Nice to have
- Line 1 HTML comment "Goal (remove later)" - remove before ship.
- "(as of Dec 15, 2026)" appears 4 times on a 30-second card. One "Prices and features as of Dec 15, 2026" line under the title would scan faster. Keep a date on any line that is quoted alone.
- "Say this plainly. The prospect can check it on Cal.com's pricing page." - good. It fits the brief's "say all of this plainly".

## Facts I could not verify
- Calendly Salesforce integration on Teams: only in the customer_research.md table, not in any sources.md row.
- Calendly HubSpot "starts on" Standard (that it is absent from Free): not stated.
- Cal.com itself no longer open source: not stated. Only the GitHub redirect to Cal.diy is sourced, with no date.
- "Your prospect's customers have likely booked through Calendly before": inference, already tagged.
- Calendly user count: 50M (About, Oct 27 copy) vs. 20M (newsroom). Unresolved conflict.
- Cal.com Notes availability: "unconfirmed" per sources.md.
- "Invitees don't need ... an account": the "account" part is in customer_research.md (Verified) but not in the sources.md quote, which says only "do not require a seat".

### Mechanical check (numbers, prices, percentages, plan names)
All found in customer_research.md or sources.md: $12, $16, $20, "over 50 million", "240+", "over a million", Dec 15 2026, 20M (cited as 20 million). Plan and product names: Free, Teams, Standard (Calendly), Cal.com Notes, Cal.ai, Cal.diy. "one-click" is the draft's paraphrase of the source's "1-click". Not found: none.
