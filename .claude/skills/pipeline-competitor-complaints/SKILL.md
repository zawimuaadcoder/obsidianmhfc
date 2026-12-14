---
name: pipeline-competitor-complaints
description: Pipeline.tech play. Reach a competitor's unhappy customers with the complaint you fix, in their own kind of words. Mines 1 to 3 star reviews and dislikes on G2 and Capterra into complaint themes, keeps only the themes the offer fixes with proof, builds the competitor's user list from technographics, reviewer companies, logo pages and job posts, adds G2 buyer intent when the user has it, infers the likely competitor for accounts with no detectable tool and names it as a question, then runs a switch-led two-step email tiered confirmed, likely and poke. USE WHEN user says "/pipeline-competitor-complaints" OR "competitor complaints play" OR "competitor review outreach" OR "G2 review mining" OR "unhappy customers of [competitor]" OR "poke the bear competitor email".
author: Pipeline.tech (https://pipeline.tech/plays/competitor-complaints)
version: 0.1.0
requires: pipeline-outbound-core
trigger: A competitor's customers, found by stack, reviews or inference, whose public complaints match what you fix
outcome: Their unhappy customers hear the complaint you fix
category: signal
channels: email, linkedin
tools: G2, Capterra, Firecrawl, Apify, Serper, BuiltWith, TheirStack, Ocean.io, Apollo, Claude, Attio, HubSpot, LeadMagic, Prospeo, MillionVerifier, BounceBan, Slack, EmailBison, Instantly, HeyReach, Google Sheets
---

# Competitor Complaints

A competitor's unhappy customers already feel the problem you fix, and their public reviews tell you the exact words they use for it. Find the companies running that competitor, match each to the complaint its segment keeps raising, and pitch the fix with a concrete reason to leave. Where no tool is detectable, a model infers the likely competitor from the website and the email names it as a question, which earns a reply even when the guess misses.

Load `pipeline-outbound-core` first. Where a step says "apply core", follow that section of the core skill.

## Inputs

Ask for these before step 1, and save them to `./pipeline-plays.config.json`:

1. The ICP in one paragraph: industries, headcount band, geography, the problem you solve, who owns it.
2. Three to six named competitors, and which of them you have won deals from.
3. Stack answers from core section 1, plus whether the user has G2 Buyer Intent.
4. The switch offer in one sentence with one proof point: a concrete reason to leave. Features only: build the offer first.

## Steps

### 1. Mine the reviews into complaint themes
Tools: G2, Capterra, Firecrawl, Apify, Claude, Google Sheets
Flow:
- Pull the low-star reviews | 1 to 3 star reviews plus the dislikes section of every review, for each named competitor | with: G2, Capterra, Firecrawl, Apify | chips: competitor, stars, dislikes, reviewer title, company size, date
- Cluster into themes | A model groups the complaints into themes with a frequency count and a one-line description in plain words, no quotes | with: Claude | chips: theme, frequency, segment, one-liner
= Keep what you fix | A theme stays only when the offer is a real fix with a proof point; the rest are dropped | with: Claude, Google Sheets | tag: proof or drop

- Name three to six competitors; the ones you have won deals from go first.
- Pull every 1 to 3 star review and every dislikes section from G2 and Capterra, with Firecrawl or an Apify actor. Keep reviewer title, size band, industry and date on each row.
- A model clusters the complaints into themes, each with a frequency, the segments raising it most, and a one-line description in buyer words.
- Keep only themes the offer fixes with a number or a named outcome as proof. Drop the rest however often they appear; three to five survive.

### 2. Build the competitor's user list
Tools: BuiltWith, TheirStack, G2, Capterra, Firecrawl, Serper, Google Sheets
Flow:
- Technographics | Domains where the competitor's tool is detectable, with the evidence string | with: BuiltWith, TheirStack | chips: domain, tool, evidence, last seen | tag: confirmed
- Reviewers and logos | Companies named on reviews, plus customer logo and case-study pages scraped from the competitor's own site | with: G2, Capterra, Firecrawl | chips: company, source URL, review date | tag: confirmed
- Footprints | Job posts naming the tool and powered-by lines found through search | with: Serper | chips: job post, powered by, post date | tag: likely
= One row per domain | Merged and deduped, each tagged confirmed, likely or unknown with its source | with: Google Sheets | chips: confirmed, likely, unknown, source

- Apply core: lists. Pull from at least two sources: technographics where the tool leaves a fingerprint, reviewer companies named on reviews, logo and case-study pages on the competitor's site, job posts and "powered by" footers.
- Tag each domain confirmed when a technographic match, a logo page or a named review backs it, likely when only a job post or footprint does, unknown otherwise, with source and date on every row.
- This is the state, not the change. Stack Switch watches a tool removed or added; this play works whoever runs the competitor today.

### 3. Add G2 buyer intent, if the user has it
Tools: G2 (option), Google Sheets
Flow:
= Intent rows | Companies that viewed the competitor's profile, your profile or a comparison page in the last 30 days, added as confirmed intent | with: G2, Google Sheets | chips: profile view, comparison view, pricing view, last 30 days | tag: skip without G2

- Only with a G2 Buyer Intent subscription. Export companies that viewed the competitor's profile, your profile or a comparison page in the last 30 days as confirmed intent rows with page type and date; comparison and pricing views outrank category views.
- No subscription: log the step as skipped and move on; the play runs on steps 2 and 4.

### 4. The poke lane: infer the competitor
Tools: Firecrawl, Claude, Google Sheets
Flow:
- Read the website | Homepage, product, integrations and careers pages for every target-segment account with no detected tool | with: Firecrawl | chips: integrations page, pricing page, careers page
= Three likely competitors | A model lists the three most likely tools in use with a confidence each; the top one becomes {COMPETITOR} on the row | with: Claude, Google Sheets | chips: {COMPETITOR}, confidence, runner-up, reasoning | tag: inference

- For every target-segment account where step 2 found nothing, fetch the homepage, product, integrations and careers pages.
- A model names the three most likely competitors in use, each with a confidence and one line of reasoning: an integration listed, a tool in a job post, the norm for that size and industry.
- The top guess goes into `{COMPETITOR}`; store the runners-up and the confidence. Below the floor the user sets (40 percent to start) the account waits.
- The guess need not be right. The email asks a question, so a wrong guess earns a correction, and a correction is a reply.

### 5. Qualify and exclude
Tools: Ocean.io, Apollo, Claude, Attio, HubSpot (option)
Flow:
- ICP check | Headcount, industry and location, then a yes or no verdict from the company website | with: Ocean.io, Apollo, Claude | tag: core: exclusions
- Competitor-side removals | Competitor staff, partners, resellers and agencies dropped | with: Claude, Apollo | chips: staff, partner, agency, reseller
= Write to the CRM | Competitor, confidence, complaint theme, lane and source URL stored on every record | with: Attio, HubSpot | chips: competitor, confidence, theme, lane, source URL

- Qualify every account against the written ICP: headcount, industry, location, and a yes or no verdict from its website.
- Apply core: exclusions. Then remove the competitor's staff, partners, resellers and implementing agencies; a partner page or headline gives them away.
- Assign each account the theme its segment raises most in step 1. Store competitor, confidence, theme, lane and source URL on the CRM record. The buyer is the function leader who owns the category, per core: enrichment.

### 6. Enrich and verify
Tools: LeadMagic, Prospeo, MillionVerifier, BounceBan
Flow:
- Email waterfall | Each vendor only sees the contacts the one before it missed | with: LeadMagic, Prospeo | tag: core: enrichment
- Two-pass verification | Valid to the main campaign, catch-all to its own campaign | with: MillionVerifier, BounceBan | tag: core: verification

- Apply core: enrichment.
- Apply core: verification.

### 7. Tier and write
Tools: Claude, Slack, Attio
Flow:
- Tier 1 | Confirmed user at an ICP account whose segment matches a top complaint theme, or any intent row: Slack alert, switch email, LinkedIn connection | with: Slack, Claude | chips: confirmed, theme match, intent | tag: high touch
- Tier 2 | Likely user at an ICP account: switch email plus LinkedIn connection | with: Claude | tag: at volume
- Tier 3 | Poke lane: the question variant, email only | with: Claude | chips: {COMPETITOR}, {COMPLAINT} | tag: inference
= Two variants | The switch variant leads with the complaint and a reason to leave; the poke variant asks a question and offers to send something | with: Claude, Attio | chips: {COMPLAINT}, {OFFER}, {PROOF}, {COMPETITOR}

- Apply core: copy and send rules.
- Tier 1: a confirmed user whose segment matches a top complaint theme, plus every intent row. Slack alert, switch email, LinkedIn connection. Tier 2: a likely user, switch email plus connection. Tier 3: the poke lane, email only.
- Switch variant: open on the complaint in the prospect's own kind of words. Never the competitor's name in the subject line, never a quoted reviewer. Then a concrete reason to leave: migration done for them, a parallel run, a contract buyout, a fixed timeline. One proof point, one direct ask. Never a feature list; feature-only displacement copy produced 0 positives from about 4,400 sends.
- Poke variant: a question, not a claim. "Most teams on {COMPETITOR} end up <complaint>, is that the case for you?" Then offer to send something, a one-page comparison or a migration checklist, never a meeting.
- Draft one switch variant per kept theme, one poke variant and a threaded nudge for email 2; show the user before upload.

### 8. Launch and report by competitor and theme
Tools: EmailBison, Instantly (option), HeyReach, Attio, Slack
Flow:
- Launch one campaign per lane | Confirmed, likely and poke each from its own inbox set, so results read on their own; stop on a reply, a booking or an open deal | with: EmailBison, Instantly, HeyReach | tag: send
= Weekly read | Sent, reply rate, interested and meetings split by competitor, by theme and by lane confirmed, likely and poke | with: Attio, Slack | chips: competitor, theme, confirmed, likely, poke

- Upload leads with `{COMPETITOR}`, `{COMPLAINT}`, `{OFFER}` and `{PROOF}`. One campaign per lane from its own inbox set; LinkedIn connections go with email 1.
- Weekly: sent, reply rate, interested, meetings, split by competitor, theme and lane. Confirmed should beat poke; if poke keeps pace, the inference is good and the lane can scale. A theme with no replies after 300 sends is retired. Corrected poke guesses become confirmed rows.
- Apply core: credits and handoff.

## Guardrails

- Never disparage a competitor or quote a reviewer. Themes are plain buyer words; review text never leaves the raw file.
- A theme must be something you fix, with proof. No proof point, no theme.
- A switch offer is required. No concrete reason to leave in one sentence, no play.
- The competitor's name never appears in a subject line, and in the body only in the poke variant, as a question.
- Never say you read their reviews or scanned their site. A poke guess is never written as fact.
- Do not run this play and Stack Switch on the same domain in the same month.

## Example run

User: "/pipeline-competitor-complaints for our support platform, mid-market SaaS 100 to 1,000 people in the US and UK, four incumbents"

1. Asked for the switch offer (free migration of macros and ticket history plus a 60-day parallel run) and its proof; confirmed BuiltWith, EmailBison, HeyReach, Attio and Slack. No G2 intent, step 3 skipped.
2. 1,840 low-star reviews across four competitors; 11 themes, 4 survived the proof check: slow vendor support, seat pricing jumps at renewal, reporting that needs an analyst, a six-week migration.
3. 612 domains confirmed by BuiltWith, 94 reviewer companies, 141 from logo pages, 230 likely from job posts; 918 after dedupe.
4. Poke lane: 1,400 accounts with no detected tool, a top competitor above the floor on 1,090.
5. ICP check passed 1,560 of 2,008; 38 removed as competitor staff, partners or agencies, 61 as customers, open deals or in sequence.
6. 1,380 function owners, 1,261 verified valid, 71 catch-all in separate campaigns.
7. 402 Tier 1, 180 Tier 2, 679 Tier 3 poke rows; four switch variants and one poke variant approved.
8. Week three: confirmed 6.1 percent reply, likely 4.2, poke 5.4 with 38 corrected guesses now confirmed; seat pricing leads, reporting retired.
