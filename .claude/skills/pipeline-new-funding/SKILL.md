---
name: pipeline-new-funding
description: Pipeline.tech play. Reach the buyer a fresh funding round will pay for, inside the spend window. Catches raises from SEC Form D filings and announced rounds, filters to the ICP, reads hiring since the round to pick the buyer, enriches and verifies, then launches a two-step cold email plus a Slack alert for Tier 1. USE WHEN user says "/pipeline-new-funding" OR "new funding play" OR "funding signal outreach" OR "reach companies that just raised" OR "Form D outreach".
author: Pipeline.tech (https://pipeline.tech/plays/new-funding)
version: 0.1.0
requires: pipeline-outbound-core
trigger: A Series A to D round in the last 7 days (Form D filing or announced round)
outcome: Meetings inside the spend window
category: signal
channels: email, linkedin, call
tools: SEC EDGAR, Serper, Ocean.io, LeadMagic, Prospeo, MillionVerifier, BounceBan, EmailBison, Attio, Slack
---

# New Funding

Fresh money is a budget window that closes. A Form D is due within 15 days of the first sale, so it often lands before the press release. Hiring since the round shows what the money is for, and that names the buyer. One short note inside 48 hours, then wait.

Load `pipeline-outbound-core` first. Where a step says "apply core", follow that section of the core skill.

## Inputs

Ask for these before step 1, and save them to `./pipeline-plays.config.json`:

1. The ICP in one paragraph: industries, headcount band, geography, the problem you solve, who owns it. If the user has an ICP file, read it.
2. Which rounds count. Default: Series A to D. Seed is skipped (rarely budget for a paid GTM stack).
3. Stack answers from core section 1.
4. The offer in one sentence and one proof point. Both go into the copy.

## Steps

### 1. Catch the raise early
Tools: SEC EDGAR, Serper, PredictLeads (optional), Crunchbase (optional)
Flow:
- Form D filings | Pulled daily from EDGAR full-text search; due within 15 days of first sale, so it often lands before the press | with: SEC EDGAR | chips: amount sold, issuer, state, date | tag: free source
- Announced rounds | News search for raises in the trailing 7 days; anything older has been worked by everyone | with: Serper, PredictLeads, Crunchbase | tag: confirm
= One row per company | Domain resolved in its own pass, since asking inline costs recall | chips: name, domain, amount, round, lead investors, source URL

- Pull new Form D filings daily from EDGAR full-text search (`https://efts.sec.gov/LATEST/search-index?q=...&forms=D`, free, no key). Keep offerings with amount sold above the user's floor (default 2M USD) and an issuer in the ICP geography.
- Confirm or add rounds with a Serper news search for "raises" OR "funding" OR "Series" in the trailing 7 days.
- Older than 7 days: skip. It has been worked by everyone.
- Write one row per company: name, domain (resolve it in a separate pass, asking inline costs recall), amount, round, lead investors, filing or article URL, date.

### 2. Filter to your ICP
Tools: Ocean.io, Apollo, Claude
Flow:
- Firmographics | Headcount, industry and location added to every row | with: Ocean.io, Apollo
- Website read | A yes or no ICP verdict with one reason, before any paid people lookup | with: Claude | tag: core: exclusions

- Enrich headcount, industry, location.
- Read each company's own website and judge ICP fit with a yes/no and one reason. Drop the no's before any paid people lookup.
- Apply core: exclusions.

### 3. Read where the money goes
Tools: Serper, Careers pages, LinkedIn
Flow:
- Roles opened since the round | The teams hiring are what the money funds | with: Serper, Careers pages, LinkedIn | chips: function, seniority, post date
= Pick the buyer the round pays for | A sales tool goes to the sales leader, a finance tool to finance; the CEO only under 50 people | chips: buyer, likely champion, round size vs headcount

- Pull open roles posted since the round. The teams hiring are what the money funds.
- Pick the buyer the round pays for: a sales tool goes to the sales leader, a finance tool to finance, a product tool to product. The CEO only when headcount is under 50 or no function head exists.
- Score round size against headcount. A large round at a small team predicts spend on exactly what they are hiring for.

### 4. Enrich and verify
Tools: LeadMagic, Prospeo, MillionVerifier, BounceBan
Flow:
- Email waterfall | Each vendor only sees the contacts the one before it missed | with: LeadMagic, Prospeo | tag: core: enrichment
- Two-pass verification | Valid to the main campaign, catch-all to its own campaign | with: MillionVerifier, BounceBan | tag: core: verification

- Apply core: enrichment (one buyer plus one likely champion per account).
- Apply core: verification.

### 5. Tier and alert
Tools: Slack, Attio
Flow:
- Tier 1 | ICP fit plus a round above the floor plus hiring in your function: a Slack card, then a personal note within 48 hours | with: Slack | chips: company, round, investors, roles opened, buyer, suggested opener | tag: high touch
- Tier 2 and 3 | Go to the campaign, written to the CRM with signal type funding | with: Attio | chips: funding, date, amount, source URL | tag: at volume

- Tier 1: ICP fit plus round above the user's Tier 1 floor (default 10M USD) plus hiring in the function you sell to. Post a Slack card with company, round, investors, roles opened, buyer, LinkedIn URL, and a one-line suggested opener. The owner sends a personal LinkedIn or email note within 48 hours.
- Tier 2 and 3: go to the campaign in step 6.
- Write every account to the CRM with signal type `funding`, date, amount and source URL.

### 6. Write and launch
Tools: EmailBison, Instantly (option), HeyReach (optional)
Flow:
- Three angles, one nudge | Congratulations is the trigger, not the message: open on what they will hire for next, one direct ask | with: Claude | chips: {ROUND}, {AMOUNT}, {HIRING_FOR}, {INVESTOR}
= Launch from its own inbox set | Starts the next business day; stops for any account that replies, books or shows as an open deal | with: EmailBison, Instantly, HeyReach | tag: send

- Apply core: copy and send rules.
- Angle: congratulations is the trigger, not the message. Open on what they will hire for next, tie your offer to that, one direct ask. Amount and lead investor are personalization, used once.
- Draft 3 angle variants for email 1 and one threaded nudge for email 2. Show them to the user for approval before upload.
- Upload leads with variables `{ROUND}`, `{AMOUNT}`, `{HIRING_FOR}`, `{INVESTOR}`; create the campaign from its own inbox set; schedule to start the next business day.
- Stop the sequence for any account that replies, books, or appears in the CRM as an open deal.

### 7. Report
Tools: Attio, Slack
Flow:
= Weekly read | Rounds caught, ICP-fit rate, Tier 1 count, sent, reply rate, interested, meetings, against the cold baseline | with: Attio, Slack

- Weekly: rounds caught, ICP-fit rate, Tier 1 count, sent, reply rate, interested, meetings. Compare against the user's cold baseline.
- Apply core: credits and handoff.

## Guardrails

- Never state the amount if the only source is a Form D with "indefinite" or a range. Say "the round" instead.
- Never mention the filing itself. "Saw you raised" is enough.
- One account, one sequence. Do not run this play and a cold play on the same domain in the same month.

## Example run

User: "/pipeline-new-funding for our sales-training offer, ICP is B2B SaaS 50 to 500 people in the US"

1. Asked for the offer line and proof, confirmed EmailBison plus Attio plus Slack.
2. Pulled 212 Form D filings and 48 news rounds for the week, 73 after geography and amount floor.
3. 31 passed the website ICP check, 4 removed as customers or open deals.
4. 27 buyers plus 19 champions found, 41 verified valid, 3 catch-all kept in a separate campaign.
5. 6 Tier 1 Slack cards posted. 35 contacts loaded into "New Funding, week 46", approved copy, scheduled for Monday.
