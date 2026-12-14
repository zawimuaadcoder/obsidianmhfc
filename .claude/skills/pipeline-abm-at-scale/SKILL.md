---
name: pipeline-abm-at-scale
description: Pipeline.tech play. One custom asset per contact, at hundreds of accounts. Starts from a funded or tiered account list, classifies B2B fit as KEEP / DROP / REVIEW, enriches product, ICPs, GTM motion and sales headcount, buckets each account by hiring signal, maps 3 to 5 tiered contacts, writes a short strategy doc per contact and sends it as the CTA over email plus LinkedIn. USE WHEN user says "/pipeline-abm-at-scale" OR "ABM at scale" OR "Dream 100 play" OR "custom asset per contact" OR "run ABM on this account list".
author: Pipeline.tech (https://pipeline.tech/plays/abm-at-scale)
version: 0.1.0
requires: pipeline-outbound-core
trigger: A funded or tiered account list (lookalike pull, database export, or the user's own targets)
outcome: One custom asset per contact, at hundreds of accounts
category: send-reply
channels: email, linkedin
tools: Ocean.io, Apollo (option), Firecrawl, Exa, Serper, Claude, Prospeo, LeadMagic, MillionVerifier, BounceBan, Google Docs, EmailBison, HeyReach, Attio
---

# ABM at Scale

ABM used to stop at 20 accounts because research, deliverables and contact maps were done by hand. This play runs the same steps over a few hundred accounts: classify, enrich, bucket by hiring signal, map 3 to 5 people, write a short strategy doc for each one. Every contact gets their own asset, because three people in a 30-person company compare what they received. One run took 413 raw accounts to about 900 unique deliverables.

Load `pipeline-outbound-core` first. Where a step says "apply core", follow that section of the core skill.

## Inputs

Ask for these before step 1, and save them to `./pipeline-plays.config.json`:

1. The account list, or pull criteria to build one. Default pull: Series C to F, 11 to 50 employees, US.
2. The ICP in one paragraph and the problem you solve.
3. The offer in one sentence and one proof point. Both go into the doc and the copy.
4. Strategy doc only (default) or doc plus a video brief the user records from.
5. Stack answers from core section 1.

## Steps

### 1. Build the account list
Tools: Ocean.io, Apollo (option), CSV (option)
Flow:
= A funded pull or your own list, deduped against the CRM | with: Ocean.io, Apollo, CSV | chips: Series C to F, 11 to 50 people, US

- Pull funded companies in the user's band, or load the user's list. A funded pull is noisy.
- Apply core: lists.
- Apply core: exclusions. Dedupe against the CRM now so warm accounts are never double-touched.

### 2. Classify B2B fit as KEEP / DROP / REVIEW
Tools: Firecrawl, Claude
Flow:
- KEEP | Continues | with: Claude | tag: verdict
- REVIEW | A 30-second human look | with: Claude | tag: verdict
- DROP | Reasons read in bulk; one reason repeating means the ICP is wrong | with: Firecrawl | tag: verdict

- Scrape homepage and about page. Give the model the ICP paragraph and the page text, and ask for one of three verdicts with a one-line reason.
- Three verdicts, not two. A hard yes/no filter throws out borderline accounts that turn out to be in market, which is lost TAM. REVIEW rows get a 30-second human look.
- Read DROP reasons in bulk. One reason repeating means the ICP definition is wrong, not the list.
- Only KEEP and approved REVIEW rows continue. A few hundred accounts classified this way costs under a dollar.

### 3. Enrich each account
Tools: Firecrawl, Exa, Serper
Flow:
= Five columns from the website and news | with: Firecrawl, Exa, Serper | chips: product, business model, top 3 ICPs, GTM motion, sales headcount, BDR with no cold email

- Pull homepage, about, services and one or two case study pages. From that text write five columns: product or service, business model, top 3 ICP segments as size plus geography plus industry, GTM motion, whether case studies exist.
- Map the sales team with one Exa search filtered to LinkedIn profiles and count titles into AE, SDR or BDR, manager, director, VP, C-suite. A BDR with no visible cold email is intent in itself.

### 4. Score six signals and assign one hiring bucket
Tools: Serper, Exa, Careers pages
Flow:
= Six weighted signals, one bucket per account | Tie goes to currently hiring; no fourth bucket | with: Serper, Exa, Careers pages | chips: currently hiring, recent hire under 90 days, no signal | tag: core: tiering

- Score six weighted signals per account: funded in the last 12 months (15), new product or market expansion (10), sales-team gripes on review sites about leads or quotas (25), new growth-stage investor (10), hiring a salesperson in the last 15 days (25), salesperson hired in the last 90 days (15). Store hit, summary and URL for each.
- The score is directional. Review sites and job boards gate access, so those signals under-fire. A low score means no confirmed signal, not no signal.
- Put every account in exactly one bucket: currently hiring, recent hire under 90 days, or no signal. If both hiring signals fire, the account goes to currently hiring. No fourth bucket; every extra bucket is another variant of every asset.
- Apply core: tiering. Two dated signals inside a quarter make the account Tier 1 and add the call layer.

### 5. Map and tier contacts
Tools: Exa, Prospeo, LeadMagic, MillionVerifier, BounceBan
Flow:
= 3 to 5 people per account, tiered | with: Exa, Prospeo, LeadMagic, MillionVerifier, BounceBan | chips: decision maker, champion, gatekeeper

- Find 3 to 5 people per account. Primary titles CRO and VP Sales; fallback founder plus head of sales when the company is too small for either.
- Tier each person: decision maker (owns the budget), champion (runs the team or feels the pain daily), gatekeeper (chief of staff, executive assistant, ops lead). A gatekeeper gets an asset too, written for someone who forwards rather than buys.
- Apply core: enrichment. Apply core: verification.

### 6. Write one asset per contact
Tools: Google Docs, Claude, Tella (optional)
Flow:
= One strategy doc per contact, five pages at most | Written for the tier; never reused across contacts at one account | with: Google Docs, Claude, Tella | chips: why now, segmentation matrix, infrastructure sketch, 30 accounts, 3 emails, CTA

- One short strategy doc per person, five pages at most: why now (from the bucket and signals), a segmentation matrix of their top 3 ICPs with a persona and buying trigger each, an infrastructure sketch sized to their sales headcount, a starter list of 30 target accounts in their best segment, three cold email variants, a closing CTA.
- Write for the tier. The decision maker's version leads with pipeline math against headcount; the champion's with the list and copy; the gatekeeper's is a one-page summary built to be forwarded.
- Never reuse a doc across contacts at the same account. Vary the opening, examples and account list, not just the name.
- Optional: a 60 to 90 second video brief per contact (what we saw, what we built, where it is) for the user to record.
- Label the CTA a strategy session or growth roadmap session, never an audit or consulting call.

### 7. Send on email and LinkedIn
Tools: EmailBison, Instantly (option), HeyReach
Flow:
= Three copy variants, one per bucket | Email 1 names the gap, email 2 carries the doc; LinkedIn connects day 1 and sends the doc on accept | with: EmailBison, Instantly, HeyReach | tag: send

- Apply core: copy and send rules.
- Three copy variants, one per bucket. Currently hiring: the doc is the pipeline the new rep inherits. Recent hire: the doc shortens the ramp. No signal: lead with the gap the enrichment found (a BDR with no cold email, no case studies, one ICP served when three are visible).
- Email 1 names the gap and says a doc exists; email 2 is the threaded nudge with the link. LinkedIn in parallel: connect on day 1, send the doc on acceptance.
- Companies past Series B already run outbound. Write to lower their cost per meeting, not to start outbound.
- Stop every contact at an account the moment one replies; hand the thread to the owner.

### 8. Log and read by bucket
Tools: Attio
Flow:
= Read by bucket and contact tier | with: Attio | chips: play, bucket, tier, asset URL, date

- Apply core: CRM and alerts. Write play name, bucket, contact tier, asset URL and date on each person.
- Weekly: accounts kept, assets produced, sent, reply and interested rate by bucket and contact tier. If no-signal matches hiring on replies, the signal scan is under-firing and needs new sources, not new copy.
- Apply core: credits and handoff.

## Guardrails

- Never mention review-site gripes or a named new hire in copy. Those signals pick the bucket, never the message.
- One contact, one asset. If a doc cannot be made unique, drop the contact, not the uniqueness.
- The doc is the CTA, not a gate. Send it in full, ask for nothing first.
- Do not run this play on an account in another play's sequence this month.

## Example run

User: "/pipeline-abm-at-scale on this Ocean.io export, we sell outsourced outbound to small B2B software companies"

1. Confirmed offer line, proof point, doc-only assets, EmailBison plus HeyReach plus Attio.
2. Loaded 413 accounts, 9 removed as customers or open deals. Fit check: 287 KEEP, 71 DROP, 46 REVIEW; 19 REVIEW rows approved by hand.
3. 306 accounts enriched; 41 flagged as BDR with no cold email.
4. Buckets: 81 currently hiring, 118 recent hire, 107 no signal. 22 accounts Tier 1 on two dated signals.
5. 912 contacts found, 847 verified across two passes, 38 catch-all in their own campaign.
6. 885 strategy docs written and linked on the CRM. Three bucket variants approved, campaigns scheduled for Monday.
