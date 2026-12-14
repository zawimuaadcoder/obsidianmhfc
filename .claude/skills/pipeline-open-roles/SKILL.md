---
name: pipeline-open-roles
description: Pipeline.tech play. Reach the hiring manager behind a net-new job post for a role your product replaces or supports. Watches public ATS feeds and job boards daily, diffs against yesterday, reads every post with a cheap model, buckets each account by hiring state, finds the leader the role reports to, then launches a two-step email quoting the post plus a Slack card and a call for Tier 1. USE WHEN user says "/pipeline-open-roles" OR "open roles play" OR "hiring signal outreach" OR "job post outreach" OR "reach companies hiring for a role we replace".
author: Pipeline.tech (https://pipeline.tech/plays/open-roles)
version: 0.1.0
requires: pipeline-outbound-core
trigger: A net-new job post for a role you replace or support
outcome: A conversation with the manager the role reports to
category: signal
channels: email, linkedin, call
tools: Greenhouse, Lever, Ashby, Serper, Careers pages, TheirStack, PredictLeads, Claude, Ocean.io, Apollo, LinkedIn, LeadMagic, Prospeo, MillionVerifier, BounceBan, Slack, Attio, EmailBison, HeyReach, Phone
---

# Open Roles

A company hiring for work your product does or supports has said the need out loud, with a date on it. The job post names the problem, the team that owns it and roughly how much they plan to spend fixing it. Write to the manager the seat reports to while it is still empty.

Load `pipeline-outbound-core` first. Where a step says "apply core", follow that section of the core skill.

## Inputs

Ask for these before step 1, and save them to `./pipeline-plays.config.json`:

1. The ICP in one paragraph: industries, headcount band, geography, the problem you solve, who owns it. If the user has an ICP file, read it.
2. The roles that signal need, written as exact title phrases, not functions. See step 1.
3. Stack answers from core section 1, plus whether the user wants a paid job feed or free sources only.
4. The offer in one sentence, one proof point, and whether the offer replaces the role or helps while they hire. Both go into the copy.

## Steps

### 1. Define the roles that signal need
Tools: Claude
Flow:
- Title phrases | Specific titles beat functions: Founding SDR beats SDR, Head of Outbound beats Sales | with: Claude | chips: exact titles, synonyms, seniority words
= Role list in writing | Each title mapped to replace or support, with the minimum req count that counts | chips: title, replace or support, min reqs

- With the user, list the exact titles that mean "they need what we sell". A specific phrase beats a generic one: "Founding SDR" beats "SDR", "Outbound Lead" beats "Sales". Add synonyms and seniority words for each.
- Mark each title as replace (your product does the job) or support (your product makes the hire productive). The copy angle differs.
- Three open reqs in the same function beat one. Set a minimum count per title where volume matters.

### 2. Pull new posts daily
Tools: Greenhouse, Lever, Ashby, Serper, Careers pages, TheirStack (option), PredictLeads (option)
Flow:
- Public ATS feeds | Greenhouse, Lever and Ashby expose JSON job boards per company, free and dated, for the whole target list | with: Greenhouse, Lever, Ashby | chips: title, location, post date, board URL | tag: free source
- Boards and careers pages | Search for the title phrases on job boards and careers pages, for companies without a public ATS | with: Serper, Careers pages | tag: fill the gaps
- Paid feeds | A single aggregated feed with post dates and counts when the target list is large | with: TheirStack, PredictLeads | tag: option
= Diff against yesterday | Only posts absent from the last snapshot count; one row per company per hiring event | chips: company, domain, title, post date, req count, source URL

- Resolve each target company's ATS. Greenhouse, Lever and Ashby serve a public JSON board per company, free and dated. Pull every board once a day.
- For companies with no public ATS, run a Serper search on the title phrases across job boards and careers pages. Add TheirStack or PredictLeads when the list is large enough that a feed is cheaper than scraping.
- Diff today's pull against yesterday's snapshot. Only net-new posts move forward. A post you have seen before is not a signal twice.
- Write one row per company per hiring event: company, domain, title, post date, req count, source URL. Keep the raw pull with a `source` column.

### 3. Read every post and check fit
Tools: Claude, Ocean.io, Apollo
Flow:
- Post read | A cheap model confirms the need from the post text, drops recruiters and agencies, flags anything older than 60 days | with: Claude | chips: need confirmed, replace or support, age flag
- ICP check | Headcount, industry and location added, then a yes or no verdict from the company website | with: Ocean.io, Apollo, Claude | tag: core: exclusions

- Have a cheap model read the full post and answer three questions: does it describe work your product does or supports, is the poster the company or a recruiter, and is it older than 60 days. Drop recruiters and agencies. Flag anything over 60 days; it stays in the data but never counts as fresh.
- Enrich headcount, industry and location. Read the company website and give a yes or no ICP verdict with one reason. Drop the no's before any paid people lookup.
- Apply core: exclusions.

### 4. Put every account in one bucket
Tools: Claude, Attio
Flow:
= Three buckets | Currently hiring, recent hire under 90 days, or no signal; a tie goes to currently hiring and there is no fourth bucket | with: Claude, Attio | chips: currently hiring, recent hire, no signal

- Every account on the list lands in exactly one bucket: currently hiring (a live post for a watched title), recent hire (someone started in the role in the last 90 days, visible on LinkedIn or the team page), or no signal.
- If an account qualifies for two, it is currently hiring. Never add a fourth bucket, and never leave an account unbucketed.
- Store the bucket on the CRM record with the post date and source URL so the weekly read in step 8 can split by it.

### 5. Find the hiring manager, enrich and verify
Tools: LinkedIn, Apollo, Ocean.io, LeadMagic, Prospeo, MillionVerifier, BounceBan
Flow:
- The leader the role reports to | Read the post for the reporting line, then confirm the person on LinkedIn; never HR or talent | with: LinkedIn, Apollo, Ocean.io | chips: manager, one champion, founder under 50 people
- Email waterfall | Each vendor only sees the contacts the one before it missed | with: LeadMagic, Prospeo | tag: core: enrichment
- Two-pass verification | Valid to the main campaign, catch-all to its own campaign | with: MillionVerifier, BounceBan | tag: core: verification

- The post usually says who the role reports to. Find that person, not the recruiter or the head of people. Under 50 people it is often the founder. Add one likely champion, a peer of the open seat or the manager's own boss.
- Apply core: enrichment.
- Apply core: verification.

### 6. Tier and alert
Tools: Slack, Attio, Phone
Flow:
- Tier 1 | ICP fit plus a senior title or three or more reqs: a Slack card, then a call with an offer that helps while they hire | with: Slack, Phone | chips: company, title, req count, post date, manager, suggested opener | tag: high touch
- Tier 2 and 3 | Go to the campaign, written to the CRM with signal type hiring | with: Attio | chips: hiring, title, post date, source URL | tag: at volume

- Tier 1: ICP fit plus either a senior title (head, director, VP, founding) or three or more open reqs in the function. Post a Slack card with company, title, req count, post date, the manager, their LinkedIn URL and a one-line opener. The owner calls within 48 hours with an offer that helps while they hire.
- Tier 2 and 3: go to the campaign in step 7. Tier 2 also gets a LinkedIn connection request.
- Write every account to the CRM with signal type `hiring`, title, post date, bucket and source URL.

### 7. Write and launch
Tools: Claude, EmailBison, Instantly (option), HeyReach
Flow:
- Quote the post | Open on the post's own words and what the empty seat costs each month; one direct ask | with: Claude | chips: {ROLE}, {POST_PHRASE}, {REQ_COUNT}, {TEAM}
- First SDR variant | Every rep takes 8 to 12 weeks to ramp: run outbound while yours ramps, then hand the system off | with: Claude | tag: variant
= Launch from its own inbox set | Email plus LinkedIn connection; stops when the post comes down or a hire is announced | with: EmailBison, Instantly, HeyReach | tag: send

- Apply core: copy and send rules.
- Angle: the post is the trigger, so quote three to six of its own words and name what the empty seat costs while it stays open (pipeline not built, calls not made, tickets not answered). One direct ask.
- Variant for a first SDR or BDR post: every rep takes 8 to 12 weeks to ramp. Offer to run outbound while theirs ramps, then hand the system over to the new hire. Sell the system, not seats.
- Draft three angle variants for email 1 and one threaded nudge for email 2. Show them to the user for approval before upload.
- Upload leads with `{ROLE}`, `{POST_PHRASE}`, `{REQ_COUNT}`, `{TEAM}`; create the campaign from its own inbox set; schedule to start the next business day. Send the LinkedIn connection on day 1 for Tier 2.
- Stop the sequence for any account that replies, books, shows as an open deal, or whose post comes down or whose hire is announced. Re-check post status daily from the same feed.

### 8. Report
Tools: Attio, Slack
Flow:
= Weekly read by bucket | Posts caught, net-new rate, ICP-fit rate, Tier 1 count, sent, reply rate, interested, meetings, split by hiring bucket | with: Attio, Slack

- Weekly: posts caught, net-new after the diff, ICP-fit rate, Tier 1 count, sent, reply rate, interested, meetings. Split every number by bucket so currently hiring and recent hire read on their own, and compare to the cold baseline.
- Apply core: credits and handoff.

## Guardrails

- A post older than 60 days is never quoted and never counts as a signal. A recent hire older than 90 days moves to no signal.
- Never write to HR, talent or a recruiter. If the reporting line cannot be found, the account waits in the bucket until it can.
- Never tell a company to stop hiring. The offer helps while the seat is empty, or replaces the seat only when the offer genuinely does that job.
- One account, one sequence. Three open reqs earn a stronger tier, not three emails. Do not run this play and a cold play on the same domain in the same month.

## Example run

User: "/pipeline-open-roles for our outbound agency, ICP is B2B SaaS 20 to 300 people in the US, watching Founding SDR, SDR, BDR and Head of Outbound"

1. Asked for the offer line and proof, set the first-SDR variant, confirmed EmailBison plus HeyReach plus Attio plus Slack.
2. Resolved 1,840 target companies to 612 Greenhouse, Lever and Ashby boards; Serper covered the rest. Day one snapshot 3,210 open posts, 94 net-new on day two across watched titles.
3. 61 posts confirmed as real need, 18 dropped as recruiters or agencies, 9 flagged over 60 days. 44 passed the ICP check, 5 removed as customers or in sequence.
4. Buckets: 39 currently hiring, 14 recent hire from the wider list, rest no signal.
5. 39 managers plus 27 champions found, 58 verified valid, 4 catch-all in a separate campaign.
6. 7 Tier 1 Slack cards posted, 3 calls booked for the week. 51 contacts loaded into "Open Roles, week 46", approved copy, scheduled for Monday.
