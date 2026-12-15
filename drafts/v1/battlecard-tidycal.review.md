# Review: battlecard-tidycal.md

Reviewed against research/customer_research.md, research/sources.md, docs/brief.md, docs/content_plan.md. The person who wrote the draft did not review it. Nothing here approves the page; the human decides at Final design.

## Verdict: fix then ship

## Must fix (accuracy, brief, competitor claims)
- "Your prospect's customers have likely booked through Calendly before. `[VERIFY: "likely" is our inference, not a measured number]`" - open [VERIFY] tag with no source. - Cut it, or turn it into Ask #1 (already there).
- "TidyCal charges a 1% platform fee on the Free and Lifetime plans. `[VERIFY: what the fee applies to, likely paid bookings; check before using it]`" - open [VERIFY]. sources.md says only "1% platform fee on Free and Lifetime", with nothing on what it applies to. - Keep the sourced sentence and drop the guess, or cut the line until it is checked.
- "**Security questions:** hand off to `[VERIFY: name of the security or solutions team]`." - open [VERIFY] placeholder. - The human names the team.
- "**Total cost.** A $29 or $79 one-time payment costs less than any Calendly paid plan within a few months." - this is the draft's own arithmetic, with no source, and "a few months" is loose. $79 vs. Calendly Standard at $10/seat/mo is 8 months. Calendly yearly billing is also paid up front, and no source says whether TidyCal Lifetime is per seat. - Show the numbers: "TidyCal: $29 or $79 once. Calendly Standard: $10 a seat a month, billed yearly ($120 a year). (as of Dec 15, 2026)"
- "**AI connection on every plan.** TidyCal lets Claude, ChatGPT or Grok read the schedule and, with permission, book and cancel meetings. This is on all plans, including Free." - undated competitor claim, and "book" goes too far. The source says it can book free booking types only, and cannot book paid types or reschedule. - "...book free booking types and cancel bookings. On all plans, including Free. (as of Dec 15, 2026)"
- "**AI writing help.** Paid plans can write booking descriptions and suggest pre-meeting questions with AI." - undated competitor claim. - Add "(as of Dec 15, 2026)". Optionally name the plans: Individual Lifetime, Agency Lifetime and Pro, not Free.
- "Pay once: Individual Lifetime is $29 and Agency Lifetime is $79..." together with Ask #2 "do you need round-robin or lead routing?" - sources.md says Agency Lifetime ($79) includes round robin and a team page. The card leaves this out, so a rep could suggest that TidyCal lacks round-robin. - Add "(round robin, team page)" after Agency Lifetime. Change Ask #2 to lead routing only, or keep both and know the answer.

## Should fix (voice, specificity, slop)
- ""TidyCal is cheaper over time. If you want a booking page your customers already know, that's Calendly."" - the objection is "Why pay every month?". The one-liner never says Calendly can be billed yearly (Standard $10 vs. $12 monthly), which is the direct answer to "every month". - Optional: "...and you can pay yearly to cut the price."
- "Calendly reports "over 50 million people across 240+ countries."" - conflicts with the newsroom's 20M / 230+, and the About copy is from Oct 27, 2026. - Same decision as the other cards.
- Brief compliance check: AI is listed as a TidyCal win and not claimed as a Calendly win. This matches the brief ("Don't claim AI as a win against ... TidyCal"). No change needed.

## Nice to have
- Line 1 HTML comment "Goal (remove later)" - remove before ship.
- The MCP help page was "last updated Nov 26, 2026 (fetched copy stored Dec 1)". If the human wants to be strict, the date on that claim is the page's, not Dec 15.
- "(as of Dec 15, 2026)" appears 3 times. Put one date line under the title.

## Facts I could not verify
- "costs less than any Calendly paid plan within a few months": not in sources. It is the draft's arithmetic.
- What the 1% platform fee applies to: not in sources.
- Whether TidyCal Lifetime pricing is per seat or per account: not in sources.
- Whether TidyCal has lead routing: not in sources.
- "Your prospect's customers have likely booked through Calendly before": inference, tagged.
- Calendly user count: 50M (About) vs. 20M (newsroom). Unresolved.

### Mechanical check (numbers, prices, percentages, plan names)
All found in customer_research.md or sources.md: $29, $79, $99, $8.25, $12 (TidyCal Pro monthly), 1%, $10 (Calendly, claims table), "over 50 million", "240+", Dec 15 2026. Plan and product names: Free / "Forever free", Individual Lifetime, Agency Lifetime, Pro, AppSumo; Claude, ChatGPT, Grok. Not found: none.
