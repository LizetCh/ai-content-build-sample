# Where these cards sit in a Calendly enablement hub

The three battlecards are one section of a larger go-to-market hub. This is how I'd structure Calendly's, and what a rep would see in the flow of work. Proposal only, nothing here is built.

## Hub structure

| Section | What goes in it | Built in this sample? |
|---|---|---|
| Product | What each plan does, in Calendly's words; Notetaker and Callie | Research only (`research/customer_research.md`) |
| Pricing | The six plans, who each is for, monthly vs. yearly | Research only |
| **Competitors** | One card per rival: Cal.com, Koalendar, TidyCal | **Yes** (`final/battlecards.html`) |
| Objections | Price, "we already use a free tool", security (hand-off) | Partly: inside each card |
| Discovery | The questions to ask on a first call | Partly: "Questions to ask" in each card |
| Onboarding | First-month path for a new rep: product, pricing, then competitors | No |

## In the flow of work

Spekit's posting describes Sidekick as living in the rep's browser and Slack, with in-flow coaching. Each card is written in sections so each part can show up on its own:

- **A competitor's name comes up** (in an email, a deal note or a call): the 20-second quick dismiss, as one short Spek.
- **One click further:** the full card, with objections, questions to ask and "don't say".
- **During a call:** the "Then ask" lines as coaching.
- **In Slack:** the stat tiles as a quick answer to "how do we compare on price?"

## Keeping it accurate

Every fact has a source URL and a date in `research/sources.md`. A scheduled job can re-check those pages and flag a card when a competitor's pricing changes. In this sample a live check already caught Cal.com changing its Notes feature since the research was done.

## Adapting to a different customer

The brief's "Customer type" line decides what changes. Calendly is B2B SaaS, so the cards compare prices openly. Other customers would get a different build:

| Customer type | What changes in the cards | What changes in the pipeline |
|---|---|---|
| SaaS (this sample) | Open price comparisons, competitor names | As built |
| Healthcare | No outcome or clinical claims; anything on HIPAA or patient data goes to compliance | Add a compliance review stage before final design |
| Fintech | Regulated claims (rates, returns, security) need approved wording and disclosures | Draft skill uses only pre-approved claim language; review flags any unapproved claim |
| Nonprofit | Audience is donors, volunteers or partners, not prospects; "alternatives" instead of competitors; no price battles | Different template: why give, impact, common questions |
