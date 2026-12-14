---
name: pipeline-founder-connections
description: Pipeline.tech play. Work the warmest list a company owns, the founder's LinkedIn network, ranked by fit instead of memory. Exports the connections of the founder and every exec with 1,000 or more, optionally the founder's own LinkedIn and X followers, dedupes across exporters, enriches company and contact from the live profile, drops people who moved outside the ICP and hands former customers to Champion Moves, excludes open deals, tiers by fit, buying role and connected-on age, then runs a founder DM and an AE call for Tier 1, a two-step email from the founder's own mailbox plus a LinkedIn message for Tier 2 and a light nurture for Tier 3, refreshed quarterly with new connections only. USE WHEN user says "/pipeline-founder-connections" OR "founder connections play" OR "mine the founder's network" OR "export my LinkedIn connections" OR "work my LinkedIn network" OR "founder network outreach".
author: Pipeline.tech (https://pipeline.tech/plays/founder-connections)
version: 0.1.0
requires: pipeline-outbound-core
trigger: A one-time export of the founder's LinkedIn connections, refreshed quarterly
outcome: Warm pipeline ranked by fit, not memory
category: first-party
channels: linkedin, email, call
tools: LinkedIn, Apify, Google Sheets, Claude, Ocean.io, Apollo, AI Ark, Attio, HubSpot, LeadMagic, Prospeo, MillionVerifier, BounceBan, Slack, Gmail, HeyReach, Phone, EmailBison, Instantly, Beehiiv
---

# Founder Connections

The warmest data a company owns sits in the founder's LinkedIn network, and it almost never gets worked, because the founder works it from memory: the twenty people who come to mind, not the three thousand who accepted a request over ten years. Half of those connections have changed jobs since, and some now hold the budget you sell into. This play exports the whole network, ranks every person by fit, and puts the founder in front of the right ones with an opener that matches how well they actually know each other.

Load `pipeline-outbound-core` first. Where a step says "apply core", follow that section of the core skill.

## Inputs

Ask for these before step 1, and save them to `./pipeline-plays.config.json`:

1. The ICP in one paragraph: industries, headcount band, geography, the problem you solve.
2. Who exports: the founder plus every exec with 1,000 or more connections, and whether the founder's own followers are included.
3. Stack answers from core section 1, plus the founder's mailbox and the AE who takes Tier 1 calls.
4. The offer in one sentence, one thing the founder can show in 15 minutes, and which customers may be named.

## Steps

### 1. Export the connections
Tools: LinkedIn, Apify (option), Google Sheets
Flow:
- Connections archive per exporter | LinkedIn Settings, Data privacy, Get a copy of your data, Connections only: name, company, position, connected on, profile URL | with: LinkedIn | chips: name, company, position, connected on, profile URL
- Every exec with 1K or more | The founder first, then every exec whose network clears 1K connections, each file tagged with the exporter's name | with: Google Sheets | chips: founder, exec, 1K floor
- Own followers | The founder's LinkedIn and X followers exported the same way and run through the same pipeline from step 2 | with: Apify | tag: option

- Have the founder go to LinkedIn Settings, Data privacy, Get a copy of your data, and tick Connections only. Request Messages as a second file if recorded interactions should count in the scoring.
- Repeat for every exec with 1,000 or more connections and tag each file with the exporter; the holder sends in step 7.
- Option: export the founder's own LinkedIn and X followers with Apify and run them through the same pipeline from step 2. Followers tier one step lower and the opener never claims a relationship.

### 2. Load and clean
Tools: Google Sheets, Claude
Flow:
- One row per person | Connected-on date and connection holder kept on every row, profile URL as the key | with: Google Sheets | chips: connected on, holder, profile URL
- Dedupe across exporters | The same person in two files becomes one row with every holder listed and the earliest connected-on date | with: Claude | chips: holders, earliest date
= Flag empty companies | Rows with no company are flagged for the live-profile check in step 3 rather than dropped | chips: no company, flag

- Load every file into one sheet, one row per person, with the connected-on date and the holder's name; both drive step 7.
- Dedupe across exporters on profile URL; a person connected to two execs is one row with both holders, and the stronger relationship sends.
- Flag rows with no company; LinkedIn leaves it blank for people between roles, and they go to the live-profile check.

### 3. Enrich the companies from the live profile
Tools: LinkedIn, Ocean.io, Apollo, AI Ark (option), Claude
Flow:
- Current company from the profile | The CSV company is years stale on half the rows; the live profile sets the company that gets enriched | with: LinkedIn, Apollo | chips: current company, domain
- Firmographics | Industry, headcount, location and funding on every current company | with: Ocean.io, Apollo, AI Ark | chips: industry, headcount, location, funding
= ICP yes or no | A verdict with one reason from the company's own website, written to the row | with: Claude | chips: ICP yes, ICP no, reason

- Resolve the current company from the live profile, not the CSV; the company column froze the day the request was accepted.
- Enrich industry, headcount, location and funding with Ocean.io or Apollo, AI Ark past a few thousand rows.
- Apply core: lists for the ICP verdict: yes or no with one reason from the company's own website, stored on the row.

### 4. Enrich the contacts and route the movers
Tools: Apollo, Prospeo, Attio, HubSpot (option), Claude
Flow:
- Title, seniority, still in role | Current title and seniority from the live profile, a still-in-role check, a decision-maker or buying-role flag by company size | with: Apollo, Prospeo, Claude | chips: title, seniority, in role, buying role
- Movers | Moved to a non-ICP company: dropped; was a customer and moved: handed to Champion Moves | with: Attio, HubSpot | chips: non-ICP drop, Champion Moves
= Exclusions and open deals | Customers, open deals and active sequences out; an open deal goes to its owner with the connection noted | with: Attio, HubSpot, Slack | tag: core: exclusions

- Pull current title and seniority, confirm they are still in role, and set the buying-role flag by the size bands in core: enrichment.
- Route the movers. Someone now at a non-ICP company is dropped. A former customer who moved belongs to Champion Moves, where the relationship rather than the connection sets the tone.
- Apply core: exclusions. An open deal goes to its owner with a Slack note that the founder is connected; the founder never cuts across a live deal.

### 5. Enrich and verify
Tools: LeadMagic, Prospeo, MillionVerifier, BounceBan
Flow:
- Email waterfall | Work address at the current company; each vendor only sees what the one before it missed | with: LeadMagic, Prospeo | tag: core: enrichment
- Two-pass verification | Valid to the main campaign, catch-all to its own | with: MillionVerifier, BounceBan | tag: core: verification
- Phone where allowed | Direct dials only for Tier 1 candidates and only where the user's rules and the recipient's region permit a call | with: Prospeo | chips: Tier 1 only, region rules

- Apply core: enrichment for the work email at the current company.
- Apply core: verification.
- Phone where the user's rules allow it, Tier 1 only. A connection with no email stays flagged and gets the LinkedIn message only.

### 6. Score and tier
Tools: Claude, Attio, Google Sheets
Flow:
- Tier 1 | ICP plus decision maker plus connected within 24 months, or any recorded interaction: a message, an event, a reply | with: Claude | chips: ICP, decision maker, 24 months, interaction | tag: high touch
- Tier 2 | ICP plus a buying role | with: Claude | chips: ICP, buying role
- Tier 3 | Partial fit: an ICP company without a buying role, or a buying role at a near-ICP company | with: Claude | chips: partial fit
= Founder approves Tier 1 | The Tier 1 list goes to the founder as a sheet before anything sends; every row to the CRM with tier, holder and connected-on date | with: Google Sheets, Attio | chips: approved, removed, reassigned

- Tier 1: ICP plus decision maker plus connected within 24 months, or any recorded interaction at any age. Tier 2: ICP plus a buying role. Tier 3: partial fit. Followers tier one step down.
- Apply core: tiering for what each tier means in touch.
- The founder reads the Tier 1 list and removes or reassigns rows: they know who is a friend rather than a buyer. Write every row to the CRM with play name, tier, holder, connected-on date and reason.

### 7. Outreach by connected-on date and holder
Tools: Claude, LinkedIn, Phone, Gmail, HeyReach, EmailBison, Instantly (option), Beehiiv
Flow:
- Opener by connected-on age | Under 12 months assumes they remember and opens direct; older gets a one-line reintroduction first | with: Claude | chips: under 12 months, over 12 months, reintroduce
- Tier 1 | A DM from the founder's own profile, then a call from an AE who names the connection | with: LinkedIn, Phone | tag: high touch
- Tier 2 | Two-step email from the founder's own mailbox plus one HeyReach message from the founder's profile | with: Gmail, EmailBison, Instantly, HeyReach | chips: {HOLDER}, {CONNECTED_YEAR}, {COMPANY}
- Tier 3 | A light nurture or an invitation to the newsletter | with: Beehiiv, EmailBison | tag: nurture

- Apply core: copy and send rules, with one change: everything comes from the holder's own profile and mailbox, never a play inbox set. The daily inbox cap still applies.
- Connected under 12 months: assume they remember and open on what the founder is building now. Older: one line of reintroduction (how and roughly when you connected), then the point.
- Tier 1: a DM from the founder's profile, then an AE calls within a week and names the connection. Tier 2: a two-step email from the founder's mailbox plus one HeyReach message. Tier 3: a light nurture or a newsletter invitation.
- The ask is to show something, never a meeting: a 15-minute look at what the founder is building, or a teardown of their setup. Draft one variant per tier and age band and show the user before upload.

### 8. Report and refresh
Tools: Attio, Slack, LinkedIn
Flow:
- Read by tier, age and holder | Replies and meetings by tier, by connected-on age band and by connection holder | with: Attio, Slack | chips: tier, age band, holder
= Quarterly refresh | Re-export each quarter and add only connections dated after the last run; never a full re-run | with: LinkedIn | chips: new rows only, quarterly

- Report replies and meetings by tier, by connected-on age band (under 12 months, 12 to 24, over 24) and by holder. The age read shows how far back the network stays warm; the holder read shows whose network to export next.
- Quarterly: re-export, keep only rows dated after the last run, and push them through steps 2 to 7.
- Apply core: credits and handoff.

## Guardrails

- Always from the founder's own profile and mailbox, never a cold inbox set. Another exec's connection is sent by that exec.
- Never pretend to remember someone. The connected-on date sets the opener; only history on record is mentioned.
- Open deals are excluded, and their owners are told about the connection.
- The quarterly refresh adds new connections only. The full list is never re-run.
- The founder approves the Tier 1 list before anything is sent.
- One person at most once per 60 days across first-party plays; a connection who is also a subscriber or a champion hears from the play with the stronger relationship.

## Example run

User: "/pipeline-founder-connections for our outbound agency, B2B SaaS 50 to 500 people in North America, founder and CRO exporting, Attio and EmailBison"

1. Asked for the offer line, what the founder can show and nameable customers; confirmed exports from the founder (4,870 connections) and the CRO (1,920), plus Attio, Gmail, EmailBison, HeyReach and Slack. Followers declined for the first run.
2. 6,790 rows loaded, 412 duplicates across exporters merged, 6,378 people; 540 with no company flagged.
3. Live profiles resolved 6,112 current companies; 2,340 people had changed company since connecting, 1,102 to companies outside the ICP. 1,580 at ICP-fit companies.
4. 697 with a buying role or partial fit; 23 former customers to Champion Moves, 38 excluded (9 deal owners notified), 24 no longer in role. 612 remain.
5. 551 work emails found, 61 flagged LinkedIn only; 518 valid, 24 catch-all to their own campaign, 9 removed. 77 direct dials for Tier 1 candidates.
6. 88 Tier 1, 301 Tier 2, 223 Tier 3. Founder removed 11 and reassigned 6 to the CRO; 77 Tier 1 approved.
7. 77 DMs over two weeks, 41 AE calls connected; 301 Tier 2 loaded into "Founder Connections, Q4" from the two mailboxes; 223 Tier 3 invited to the newsletter.
8. Week six: 31% reply rate on Tier 1 and 14 meetings; Tier 2 at 9% and 11 meetings; the under-12-months band replied at twice the rate of over-24. Refresh set for February.
