---
name: pipeline-closed-lost-revival
description: Pipeline.tech play. Revive closed-lost, stalled, no-show and churned deals plus the not-now and neutral replies that never booked, by naming the real blocker from the loss reason and the call recordings, queueing each account to a window set per blocker, checking what actually changed when the window opens (new decision maker, funding, hiring, stack change, shipped feature, competitor renewal), then re-engaging the old champion with a personal note and call and the new committee with a two-step email built on the change. USE WHEN user says "/pipeline-closed-lost-revival" OR "closed lost revival" OR "revive dead deals" OR "re-engage closed lost" OR "work the not-now bucket" OR "retarget neutral replies" OR "reopen old deals".
author: Pipeline.tech (https://pipeline.tech/plays/closed-lost-revival)
version: 0.1.0
requires: pipeline-outbound-core
trigger: A loss-reason window plus a detected change, or a neutral reply that never converted
outcome: A deal reopened on what changed
category: signal
channels: email, linkedin, call
tools: Attio, HubSpot, EmailBison, Fireflies, Gong, Claude, Serper, Apollo, Ocean.io, LinkedIn, BuiltWith, LeadMagic, Prospeo, MillionVerifier, BounceBan, Slack, Instantly, HeyReach, Phone, Google Sheets
---

# Closed-Lost Revival

These accounts already know you, they sat through a call or at least replied, and the CRM holds the reason they said no. That makes them the cheapest pipeline you will ever build, and the easiest to burn with a "just checking in" that proves nothing moved. The opener is never a check-in; it names what changed since the last conversation and ties it to the reason the deal stopped.

Load `pipeline-outbound-core` first. Where a step says "apply core", follow that section of the core skill.

## Inputs

Ask for these before step 1 and save them to `./pipeline-plays.config.json`:

1. The ICP in one paragraph, and the offer in one sentence with one proof point.
2. Stack answers from core section 1, plus where closed-lost deals, call recordings and reply buckets live.
3. The loss-reason field and its values, and how far back to pull (default 24 months).
4. The switch offer for competitor losses: the concrete reason to leave an incumbent, in one line.

## Steps

### 1. Pull both feeds
Tools: Attio, HubSpot (option), EmailBison, Instantly (option), Google Sheets (option)
Flow:
- CRM feed | Deals closed-lost, stalled, no-show or churned in the lookback window, with loss reason, close date, champion and blocker | with: Attio, HubSpot | chips: loss reason, close date, champion, blocker
- Reply feed | Not-now replies with a date, plus neutral or interested replies that never booked, pulled from Reply Routing | with: EmailBison, Instantly | chips: not now, neutral, interested no booking, reply date
= Exclude and merge | Customers and open deals out, one row per account with both feeds marked | with: Google Sheets | tag: core: exclusions

- Export every deal closed-lost, stalled past 60 days, no-show without a rebook, or churned, with loss reason, close date, champion, blocker and owner.
- Pull the reply buckets from Reply Routing: not-now with the date given, and every neutral or interested reply that never became a booking. That second group is the cheapest revival list there is; they already answered once.
- Remove customers and open deals, then apply core: exclusions. Merge on domain with a `feed` column (crm, reply, both).

### 2. Name the real blocker
Tools: Fireflies, Gong (option), Claude
Flow:
- Read the loss reason | The rep-entered field is the starting point, not the answer | with: Claude | chips: timing, budget cycle, competitor, missing feature, champion left, no decision maker
= Read the calls | Where recordings or transcripts exist, a model reads the last two calls and writes one line per account with the actual objection and the evidence | with: Fireflies, Gong, Claude | tag: one line per account

- Rep-entered loss reasons are often polite fiction: "timing" covers a lost champion, "budget" covers a cheaper competitor.
- Where call notes or transcripts exist, a model reads the calls themselves and writes one line per account: the actual objection, who raised it, and the quote that proves it. One blocker per account: timing, budget cycle, competitor, missing feature, champion left, no decision maker.
- For reply-feed rows with no call, the reply text is the evidence. "Not now, back in Q2" is timing with a date; a neutral "send me more info" that went nowhere is no decision maker.
- Write the blocker, the evidence line and the source to the CRM. Nothing in this step is sent to anyone.

### 3. Set the window per blocker
Tools: Claude, Attio, HubSpot (option)
Flow:
- Window rules | Timing next quarter; budget next fiscal cycle; competitor 60 to 90 days before their renewal; missing feature the day it ships; champion left when a replacement is hired; not-now the date given, else 90 days | with: Claude | chips: next quarter, fiscal cycle, 60 to 90 days pre-renewal, ship date, replacement hired, 90 days
= Queue to a date | Every account gets a revival date on the CRM record and sits silent until then | with: Attio, HubSpot | tag: dated recall

- Timing: the start of the next quarter. Budget cycle: 60 days before the next fiscal year, before the plan locks. Competitor: 60 to 90 days before their renewal, usually the anniversary of the loss.
- Missing feature: the day it ships. Champion left: when a replacement is hired, which step 4 detects. Not-now reply: the date they gave, else 90 days from the reply.
- Write the revival date and the blocker to the CRM. No date is a mistake, not a free pass to email.

### 4. Check what changed when the window opens
Tools: Serper, Apollo, Ocean.io, LinkedIn, BuiltWith, Claude
Flow:
- People and money | New decision maker or champion in the seat, funding announced, hiring in the function you sell into | with: LinkedIn, Apollo, Serper | chips: new DM, new champion, round, open roles
- Stack and product | Competitor removed or added, the missing feature shipped on your side, the competitor's renewal month arriving | with: BuiltWith, Ocean.io, Serper | chips: stack change, feature shipped, renewal month
= Why-now line or back to the queue | A model writes one line from the evidence; no evidence means another cycle in the queue and no email | with: Claude | tag: never on nothing

- On the revival date, run a job-change check on the champion and the blocker, a news search, a hiring check on the function, and a stack check on the domain. For missing-feature rows, confirm the feature shipped first.
- The change has to answer the blocker. Funding answers budget; a new VP answers no decision maker or champion left; a competitor dropped from the stack answers competitor; hiring in the function answers timing.
- A model writes the why-now line from the evidence with the source URL. Nothing changed means back to the queue for another cycle. Never reach out on nothing.

### 5. Check the people
Tools: LinkedIn, Apollo, LeadMagic, Prospeo, MillionVerifier, BounceBan
Flow:
- Old champion | Still there, moved internally, or gone; a champion who left goes to Champion Moves at their new company | with: LinkedIn, Apollo | chips: still there, new title, left, new company
- New committee | Who holds the seat now and who sits beside them, by company size | with: Apollo | tag: core: enrichment
= Enrich and verify | Waterfall on every new address and two-pass verification before any send | with: LeadMagic, Prospeo, MillionVerifier, BounceBan | tag: core: verification

- Confirm the old champion is still at the company. If they left, hand them to Champion Moves at the new company, and keep this account in the play for the new committee.
- Map the committee now: the buying seat plus one level up, by the decision-maker rules in core. Apply core: enrichment. Apply core: verification.
- The old champion first, the new committee second. Store both on the CRM record with their role in the old deal.

### 6. Re-engage on what changed
Tools: Claude, Phone, LinkedIn, HeyReach, EmailBison, Instantly (option)
Flow:
- Old champion, day 0 | A personal note from the original owner and a call the same day: when we spoke in that month this was the problem, since then this changed, worth another look | with: Phone, LinkedIn, HeyReach | chips: {LAST_CALL_MONTH}, {BLOCKER}, {CHANGE}, {OWNER}
- New committee, day 2 | Two-step email that names the earlier conversation at the company and the change, without pretending to know them | with: Claude, EmailBison, Instantly | tag: send
= Competitor losses | A switch offer with a concrete reason to leave, never a feature list | with: Claude | tag: switch offer

- Apply core: copy and send rules.
- The frame: "when we spoke in {LAST_CALL_MONTH}, {BLOCKER} was the problem; since then {CHANGE}; worth another look?" The change is the subject, the blocker is proof you listened, and the ask is small.
- Old champion, day 0: a personal note from the original deal owner plus a call the same day. It reads like a person who remembered, not a sequence.
- New committee, day 2: the two-step email. Step one names the earlier conversation at their company, the blocker and the change; step two is the threaded nudge.
- Competitor losses need a switch offer: a concrete reason to leave, such as a done-for-you migration or a term that undercuts their renewal. Feature lists against an incumbent get nothing.
- Value CTA, never a meeting ask, unless the reply bucket shows they asked for a call. Show the champion note, both emails and the switch variant to the user before upload.

### 7. Reopen, log and tune
Tools: Attio, HubSpot (option), Slack
Flow:
- Reopen and alert | A reply or a booking reopens a new deal linked to the old one and the owner hears in Slack with the why-now line | with: Attio, HubSpot, Slack | chips: linked deal, revival cycle, blocker, feed
= Weekly read by blocker and feed | Queued, windows opened, changes found, contacted, replies, reopened, split by blocker type and by CRM versus reply feed | with: Attio, Slack | tag: tune the windows

- On a reply or a booking, create a new deal linked to the old one with the blocker, the change and the cycle number. Slack the original owner with the why-now line.
- Log every cycle on the account, including silent ones.
- Weekly: queued, windows opened, changes detected, contacted, reply rate, interested, reopened, split by blocker type and by feed. Tune the windows by which blockers actually revive.
- Apply core: credits and handoff.

## Guardrails

- No reach-out without a change that answers the blocker. A window opening is permission to look, not to email.
- Never a check-in, never "circling back", never a feature list to someone who chose a competitor.
- Someone who was never on the call is never told "when we spoke".
- CRM loss reasons are a hypothesis until a call or a reply confirms them.
- Not-interested inside 180 days stays excluded through core. A dated no is not a not-now.
- One account, one cycle at a time. Two feeds on one domain is one revival; a reopened deal pauses every other play on that domain.

## Example run

User: "/pipeline-closed-lost-revival for our data platform, mid-market B2B, 24 months of closed-lost in Attio, calls in Fireflies, replies in EmailBison"

1. Confirmed the stack; switch offer set as a 30-day migration done for them.
2. CRM feed 412 deals; reply feed 96 not-now and 231 neutral or interested that never booked. 61 removed through exclusions; 678 accounts after the merge.
3. 287 accounts had a recording; the model moved 94 to a different blocker than the rep entered. Split: 198 timing, 141 budget, 117 competitor, 64 missing feature, 83 champion left, 75 no decision maker.
4. 214 windows opened in month one. 71 showed a change that answered the blocker: 19 new leaders, 23 funding or hiring, 14 competitor removed from the stack, 15 shipped features. 143 back to the queue.
5. 44 old champions still in seat, 27 handed to Champion Moves; 118 committee contacts, 101 verified valid, 6 catch-all in their own campaign.
6. 44 champion notes and calls on day 0, 7 calls answered; 101 committee contacts loaded into "Closed-Lost Revival, November", 14 on the switch variant; copy approved before upload.
7. Week 4: 31 replies, 12 interested, 9 deals reopened and linked to the old ones. Timing revived at twice the rate of budget; competitor window moved from 90 to 60 days.
