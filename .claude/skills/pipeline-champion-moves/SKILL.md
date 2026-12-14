---
name: pipeline-champion-moves
description: Pipeline.tech play. Reach a past buyer, user or advocate on the day they land somewhere new with budget and a problem they already know you solve. Builds a champion roster from the CRM and the product, re-enriches it monthly for company and title changes alongside LinkedIn job-change alerts, confirms every move with a second source, checks the new company against the ICP, flags the hole left at the old account to its owner the same day, then routes by relationship strength: a personal note and a call from the original owner for past buyers, a personal email then a two-step sequence for users and advocates. USE WHEN user says "/pipeline-champion-moves" OR "champion moves" OR "champion tracking" OR "past customer changed jobs" OR "our champion left" OR "track where our users went".
author: Pipeline.tech (https://pipeline.tech/plays/champion-moves)
version: 0.1.0
requires: pipeline-outbound-core
trigger: A past buyer, user or advocate lands at an ICP company
outcome: A meeting at the new logo
category: signal
channels: email, linkedin, call
tools: Attio, HubSpot, Salesforce, Google Sheets, Apollo, AI Ark, LinkedIn, Sales Navigator, Ocean.io, Claude, LeadMagic, Prospeo, MillionVerifier, BounceBan, Slack, HeyReach, Phone, EmailBison, Instantly, Gmail
---

# Champion Moves

The warmest cold email there is goes to someone who already bought from you, used you or vouched for you, on the day they land somewhere new with budget and a problem they know you solve. The trust a stranger would have to earn is already on record in your CRM. This play keeps a roster of those people, watches for the move, and puts the person who worked with them in front of them before the new stack is decided.

Load `pipeline-outbound-core` first. Where a step says "apply core", follow that section of the core skill.

## Inputs

Ask for these before step 1 and save them to `./pipeline-plays.config.json`:

1. The ICP in one paragraph: industries, headcount band, geography, the problem you solve.
2. Where the relationship history lives: CRM, product user list, event lists, newsletter replies, and who owned each account.
3. Stack answers from core section 1.
4. Which results and customer names may be named in writing.

## Steps

### 1. Build the champion roster
Tools: Attio, HubSpot (option), Salesforce (option), Google Sheets, Claude
Flow:
- Contacts from closed-won | Every contact at a closed-won account tagged by their role in the deal; the product user list fills the daily-user gap the CRM misses | with: Attio, HubSpot, Salesforce | chips: signer, champion, daily user
- Warm non-customers | Churned on good terms, replied interested or booked but never closed, met at an event, wrote back to the newsletter | with: Attio, Google Sheets | chips: churned well, interested, booked, event, newsletter reply
= Tag relationship strength | Bought, used, advocated or met, plus the account owner at the time and the result they saw where it is on record | with: Claude | chips: bought, used, advocated, met, result on record

- Export every contact at a closed-won account and tag their role in the deal: signer, champion, daily user. The product's user list knows who logged in every day, and those people move too.
- Add the warm non-customers: churned on good terms, replied interested or booked but never closed, event contacts, newsletter readers who wrote back.
- Tag every row with relationship strength (bought, used, advocated, met), the owner at the time, and the result they saw where it is on record. No record, no number in the copy.

### 2. Watch for moves
Tools: Apollo, AI Ark (option), LinkedIn, Sales Navigator
Flow:
- Monthly re-enrichment | Current company, title and start date on every roster row, run on the same day each month so the delta is clean | with: Apollo, AI Ark | chips: company, title, start date
- Job-change alerts | The roster saved as lead lists so changes surface between monthly runs | with: LinkedIn, Sales Navigator | tag: second feed
= Move or promotion | A changed company is a move and runs this play; a changed title at the same company is a promotion and goes to its own lane | chips: move, promotion

- Re-enrich current company, title and start date on every roster row on the same day each month. Apollo for most rosters, AI Ark past a few thousand rows.
- Load the roster into Sales Navigator as saved lead lists so alerts arrive between runs.
- A changed company is a move and continues here. A changed title at the same company is a promotion: a congratulations note from the owner, then back to the roster, never a sequence.

### 3. Confirm and qualify the landing
Tools: LinkedIn, Ocean.io, Apollo, Claude, Attio
Flow:
- Second source | LinkedIn profile or the new company's team page before any move counts, with start date and previous company | with: LinkedIn, Claude | chips: confirmed, start date, source URL
- ICP check on the new company | Headcount, industry, location and a yes or no with one reason from the website | with: Ocean.io, Apollo, Claude | tag: core: exclusions
= Customer or open deal | A landing at a current customer or open deal becomes an expansion intro routed to that account's owner, not a sequence | with: Attio | tag: expansion intro

- Confirm every move with a second source. One feed gets start dates wrong by months and reads an advisory role as a move.
- ICP check on the new company: headcount, industry, location, a yes or no with one reason. Apply core: exclusions. The relationship does not make a non-ICP company ICP.
- If the new company is already a customer or an open deal, this is not a sequence. Write it as an expansion intro and route it to that account's owner, who just gained an internal ally.

### 4. The hole left behind
Tools: Slack, Attio, HubSpot (option)
Flow:
= Same-day alert to the old account's owner | The account just lost its internal advocate and needs a new one; log a churn flag with the departed champion's role and date | with: Slack, Attio, HubSpot | chips: account, departed champion, role, owner | tag: retention

- When the person leaving sits at a current customer, Slack the account owner the same day. The account just lost its internal advocate; the next renewal runs through someone who did not pick you.
- Log a churn flag with the departed champion's role and date. The owner maps who holds the seat now and books a call within two weeks. A retention step, and it lives here because the signal arrives here first.

### 5. Enrich and verify the new address
Tools: LeadMagic, Prospeo, MillionVerifier, BounceBan
Flow:
- Email waterfall at the new company | The new work address, never the one on the old record; each vendor only sees what the one before it missed | with: LeadMagic, Prospeo | tag: core: enrichment
- Two-pass verification | Valid to the main campaign, catch-all to its own | with: MillionVerifier, BounceBan | tag: core: verification

- Find the address at the new company; the old one is dead or forwards to a stranger.
- New addresses reach the vendors two to four weeks after the start date, so re-run the waterfall weekly on empty rows. LinkedIn carries the personal note meanwhile.
- Apply core: enrichment. Apply core: verification.

### 6. Tier and route
Tools: Slack, Attio, Phone, LinkedIn, Gmail
Flow:
- Tier 1: bought | Past buyer at an ICP landing: the original owner sends a personal note and calls, never a campaign | with: Slack, Phone, LinkedIn, Gmail | tag: high touch
- Tier 2: used or advocated | Personal email from the person who worked with them, then a two-step sequence from that same inbox if silent at day 14 | with: Gmail, Attio | chips: personal first, sequence second
- Tier 3: met | Two-step sequence from the owner's own inbox | with: Attio | chips: event, newsletter reply

- Tier 1: they bought, and the new company fits. Slack the original owner with the move, the shared history and a one-line opener. The owner sends a personal note from their own inbox and calls. No campaign for Tier 1, ever.
- Tier 2: they used it or advocated for it. The person who worked with them writes a personal email; if silent by day 14, a two-step sequence follows from the same inbox.
- Tier 3: met only. Two-step sequence from the owner's own inbox.
- Write every row to the CRM with play name, tier, relationship strength, old account, new company, start date and source URL. If a cold play is working the new company, the champion wins and the cold row pauses.

### 7. Write and launch
Tools: Claude, Gmail, EmailBison, Instantly (option), HeyReach
Flow:
- Congratulate and recall | The move named specifically, one line of shared history with the result only if on record and permitted, an offer to show how it would look at the new company | with: Claude | chips: {NEW_COMPANY}, {OLD_COMPANY}, {RESULT}, {OWNER_NAME}
- Ask for the committee later | The new committee is asked for only after they reply; email 1 asks for nothing but a look | with: Claude | tag: one ask
= Launch from the owner's inbox | Personal note any time after the move is public, business ask from day 14, stop at day 90 or on a reply | with: Gmail, EmailBison, Instantly, HeyReach | tag: send

- Apply core: copy and send rules, with one change: these emails come from a named person's real inbox, not a play inbox set.
- Email 1: congratulate on the specific move, recall the shared history in one line (what they used it for and the result, named only if on record and permitted), offer to show how it would look at the new company. Email 2 is a threaded nudge.
- The committee ask lives in the reply thread, never in the sequence.
- Draft one variant per tier and show them to the user before anything sends. Load Tier 2 and 3 with `{NEW_COMPANY}`, `{OLD_COMPANY}`, `{RESULT}` and `{OWNER_NAME}`; stop at day 90 or on a reply.

### 8. Report monthly
Tools: Attio, Slack
Flow:
= Monthly read by tier | Moves caught, promotions split out, ICP landings, expansion intros, meetings, churn flags raised at the old accounts | with: Attio, Slack

- Monthly, after the re-enrichment run: moves caught, ICP landings, expansion intros, notes sent, sequences started, reply rate, meetings, plus churn flags raised at old accounts and how many got a new contact mapped.
- Apply core: credits and handoff.

## Guardrails

- A personal note may go any time after the move is public; the business ask waits until day 14.
- No overlap with New Leader in Seat. That play watches the buying seat at target accounts for any newcomer; Champion Moves watches the people who already know you, wherever they land. A person in both is removed from New Leader in Seat; the champion relationship wins.
- Always from the person who worked with them, never a cold inbox set. If that person has left, the owner who inherited the relationship sends, and the email says so.
- Never reveal CRM detail they would not expect you to remember. A result they reported on a call is fair; seat count, contract value or a support ticket is not.
- A champion who lands outside the ICP gets a congratulations note and stays on the roster. The roster is never a cold list.

## Example run

User: "/pipeline-champion-moves for our outbound agency, 140 closed-won accounts over four years, Attio plus a product user export"

1. Asked for nameable results and account owners; confirmed Attio, Apollo, Sales Navigator, EmailBison, Gmail and Slack.
2. Roster: 612 rows. 318 at closed-won accounts (97 signers, 141 champions, 80 daily users), 64 churned well, 146 interested but never closed, 84 event and newsletter contacts. 221 bought, 119 used, 58 advocated, 214 met.
3. First monthly run: 41 changes, 29 moves, 12 promotions to their own lane. Sales Navigator added 6 moves between runs.
4. 35 moves, 31 confirmed; 17 at ICP companies, 3 at current customers routed as expansion intros, 11 outside the ICP, congratulations note only.
5. 9 departed champions sat at current customers: 9 same-day Slack alerts and churn flags, 6 new contacts mapped within two weeks.
6. 14 new addresses found, 3 waiting for next week's re-run; 13 verified valid, 1 catch-all in its own campaign.
7. 6 Tier 1: personal notes and calls from the original owners, 4 calls held. 7 Tier 2: 3 replied inside 14 days, 4 moved to the two-step sequence. 4 Tier 3 loaded from the owner's inbox.
8. Month one: 5 meetings at new logos, 3 expansion intros, 9 churn flags raised.
