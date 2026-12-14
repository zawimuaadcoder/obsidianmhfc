---
name: pipeline-newsletter-readers
description: Pipeline.tech play. Turn a newsletter list into pipeline without burning it. Resolves every work-email domain to a real employee count, writes a size field on every subscriber, builds three dynamic segments with their own welcome flow and offer, then pulls the readers who clicked twice, replied or just signed up each week, matches them to a person and a company, scores fit and click depth, and has the author start the conversation for Tier 1 while Tier 2 gets a connection and a two-step email from separate inboxes. USE WHEN user says "/pipeline-newsletter-readers" OR "newsletter readers play" OR "work the newsletter list" OR "segment the newsletter by company size" OR "newsletter clickers outreach" OR "turn subscribers into pipeline".
author: Pipeline.tech (https://pipeline.tech/plays/newsletter-readers)
version: 0.1.0
requires: pipeline-outbound-core
trigger: Repeat clicks, a reply or a new signup; opens never count
outcome: Readers become pipeline without leaving the list
category: first-party
channels: email, linkedin
tools: Beehiiv, n8n, Claude, Ocean.io, Apollo, AI Ark, LeadMagic, Prospeo, MillionVerifier, BounceBan, Attio, HubSpot, Slack, LinkedIn, Gmail, HeyReach, EmailBison, Instantly, Google Sheets
---

# Newsletter Readers

A newsletter list is the warmest list a company owns and usually the least worked, because everyone is afraid of burning it. The readers who click twice, reply or just arrived are already a pipeline source; the question is how to reach them without turning the list into a cold campaign. Segment by real company size, give each segment its own offer, and let the author start the conversation instead of a cold inbox.

Load `pipeline-outbound-core` first. Where a step says "apply core", follow that section of the core skill.

## Inputs

Ask for these before step 1, and save them to `./pipeline-plays.config.json`:

1. The ICP in one paragraph: industries, headcount band, geography, the problem you solve, who owns it.
2. The newsletter platform, the author whose name is on the issues, and the author's own mailbox and LinkedIn profile.
3. Stack answers from core section 1, plus the size bands if they exist (default: under 11, 11 to 50, 51 and up).
4. One offer per size band in one sentence each, and the lead magnets currently live.

## Steps

### 1. Segment by real company size
Tools: Beehiiv, n8n, Ocean.io, Apollo, AI Ark (option)
Flow:
- Resolve every work domain | Each work-email domain becomes an employee count; personal addresses default to the smallest band | with: Ocean.io, Apollo, AI Ark | chips: domain, employee count, personal email
- Write the size field | One size value on every subscriber record, with the enrichment date | with: n8n, Beehiiv | chips: under 11, 11 to 50, 51 and up, unresolved
= Dynamic segments on a schedule | Segments built on the size field; the sync runs on a timer so a new signup is classified within the hour | with: n8n, Beehiiv | tag: hourly

- Export every subscriber and resolve each work-email domain to an employee count with Ocean.io or Apollo, AI Ark when the list is large. Self-reported headcount is unreliable, so the domain is the source of truth.
- Personal addresses are allowed for a plain signup and default to the smallest band. Unresolved work domains default there too, flagged for a retry.
- Write one size field on every subscriber and build three dynamic segments on it: under 11, 11 to 50, 51 and up. Add a fourth above 500 only once the third band is large enough to split.
- Run the sync as a scheduled script or an n8n flow every 15 minutes, so a new signup is classified within the hour and lands in the right welcome flow.

### 2. One welcome flow and one offer per segment
Tools: Beehiiv, Claude
Flow:
- Smallest band | Self-serve or community offer; free resources and the entry product | with: Claude | chips: self-serve, community, free resources
- Middle band | The core service and a call; insight posts and in-depth breakdowns | with: Claude | chips: core service, book a call
- Largest band | The sales-team integration story: more pipeline per rep, not outsourced email | with: Claude | chips: sales-team integration, per-rep output
= Four then daily | Four emails in the first 24 hours, then a daily sequence for 30 days per segment; new signups only | with: Beehiiv | tag: new signups only

- Write a distinct welcome flow per band with Claude. The smallest band hears the self-serve or community offer, since a done-for-you service will not fit. The middle band hears the core service and is asked for a call. The largest band hears how the offer plugs into an existing sales team, framed as output per rep.
- Four emails in the first 24 hours, then a daily email for 30 days, each segment on its own track.
- Only new signups are enrolled. Existing subscribers are classified for targeting but never dropped into a welcome flow they did not sign up for.

### 3. Pull the engaged readers weekly
Tools: Beehiiv, Google Sheets
Flow:
- Repeat clickers | Two or more clicks in 30 days, with the topics clicked | with: Beehiiv | chips: clicks, topics, last click date
- Repliers | Anyone who replied to an issue, with the reply text | with: Beehiiv | chips: reply, issue
- New signups | Signed up in the last 30 days, with the lead magnet or source they came from | with: Beehiiv | chips: signup date, lead magnet, source

- Every week, pull three groups: readers who clicked two or more times in 30 days with the topics clicked, readers who replied to an issue, and readers who signed up in the last 30 days with the lead magnet or source they came from.
- Opens never count. Open tracking is noise from mail clients and privacy proxies; a click is a choice.
- One row per reader in a working sheet with segment, group, topics and dates.

### 4. Match each reader to a person and a company
Tools: LeadMagic, Prospeo, LinkedIn, Ocean.io, Apollo, Claude
Flow:
- Personal email to person | Personal addresses resolved to a LinkedIn profile and a work domain through the waterfall | with: LeadMagic, Prospeo, LinkedIn | tag: core: enrichment
= Company and ICP check | Headcount, industry and location, then a yes or no from the company website with one reason | with: Ocean.io, Apollo, Claude | chips: company, title, ICP yes or no, reason

- Work emails already carry a domain. Personal addresses go through the waterfall to find the LinkedIn profile and current employer. A personal address with no company match stays a reader and leaves this list.
- Enrich the company: headcount, industry, location, and a yes or no ICP verdict from a cheap model reading the website, with one reason. Record the title.

### 5. CRM check
Tools: Attio, HubSpot (option)
Flow:
= Customers and open deals to their owner | Matched against the CRM; existing relationships leave the list with the clicks as a note on the record | with: Attio, HubSpot | tag: core: exclusions

- Match every reader against the CRM. Customers and open deals go to their owner with the clicked topics as a note; a customer reading the pricing page is an expansion conversation, not a cold one.
- Apply core: exclusions. Anyone in an active sequence or recently not interested stays a reader only.

### 6. Score fit and interest
Tools: Claude, MillionVerifier, BounceBan
Flow:
- Fit plus click depth | ICP fit from step 4 combined with how deep the clicks go; pricing, services and case-study clicks rank highest | with: Claude | chips: ICP fit, click depth, pricing, services, case study
- Replies and magnets | A reply outranks every click; a lead-magnet signup carries the magnet as its topic | with: Claude | chips: reply, lead magnet
= Verify resolved addresses | Any work address found in step 4 passes two verifiers before it is used | with: MillionVerifier, BounceBan | tag: core: verification

- Score ICP fit and interest with Claude. Interest is click depth, with pricing, services and case-study clicks at the top and educational clicks below. A reply sits above everything. A new signup inherits the lead magnet as its topic.
- Any work address resolved in step 4 goes through core: verification before it is used.

### 7. Tier and route the outreach
Tools: Slack, LinkedIn, Gmail, HeyReach, EmailBison, Instantly (option), Attio
Flow:
- Tier 1 | Slack alert, then a personal note from the author on LinkedIn or from the author's own mailbox, on the topic they clicked | with: Slack, LinkedIn, Gmail | chips: name, company, segment, topic, click count | tag: author first
- Tier 2 | HeyReach connection plus a two-step email from separate inboxes on the topics they read | with: HeyReach, EmailBison, Instantly | tag: at volume
- Tier 3 | Stays in the daily issues; written to the CRM with the score | with: Attio | chips: newsletter reader, tier, topics

- Tier 1: ICP fit plus a reply or buying-topic clicks. Slack alert with the topics and a one-line opener. The author sends a personal note on LinkedIn or from their own mailbox: thanks for reading, the topic they clicked keeps coming up with teams like theirs, how are they handling it. Never from the newsletter sender address.
- Tier 2: ICP fit with educational clicks or a lead-magnet signup. HeyReach connection and a two-step email from inboxes separate from the newsletter, on the topics they read. Apply core: copy and send rules.
- Tier 3: acceptable fit. No outreach; the daily issues continue.
- Every reader stays subscribed whatever the tier. Write every contacted person to the CRM with play name, segment, tier, topics and date.

### 8. Report weekly by segment and topic
Tools: Beehiiv, Attio, Slack
Flow:
= Weekly read by segment and topic | Segment sizes, click-to-tier rates, replies, meetings, and which topics produce buyers, sent to whoever writes the issues | with: Beehiiv, Attio, Slack

- Weekly: segment sizes, readers pulled, click-to-tier rates, Tier 1 notes sent, replies, meetings, pipeline, split by segment and topic. The topic column tells the author which subjects produce buyers.
- Send the read to whoever writes the issues so next week's content follows the topics that convert.
- Apply core: credits and handoff.

## Guardrails

- Opens never count. Clicks, replies and signups do.
- Size comes from the domain, never from a self-reported field. A form headcount is a hint at best.
- No reader is ever unsubscribed, moved or removed from the daily issues because they received outreach. The list is the asset; the outreach is a layer on top.
- The first touch comes from the author or a human, never from the newsletter sender address.
- Existing subscribers never get a welcome flow. Classification applies to everyone; enrollment applies to new signups only.
- One person is contacted at most once per 60 days across all first-party plays. A reader who also hit the website is one signal, not two emails.

## Example run

User: "/pipeline-newsletter-readers for our outbound agency, B2B SaaS and agencies 11 to 500 people in the US, a 4,200-subscriber daily newsletter written by the founder"

1. Asked for the author's mailbox and profile, the three offers and the live lead magnets; confirmed the stack.
2. 4,200 subscribers: 2,960 work emails resolved to 1,870 domains, 1,240 personal addresses defaulted to the smallest band. Segments: 1,980 under 11, 1,410 at 11 to 50, 810 at 51 and up.
3. Three welcome flows approved, 34 emails each, enrollment on for new signups only. 61 new signups in week one, all classified within the hour.
4. Weekly pull: 312 readers clicked twice or more, 19 replied, 118 signed up in 30 days; 449 rows after dedupe.
5. 214 personal addresses matched to a profile and a work domain, 98 left as readers. 196 of 351 companies ICP fit.
6. 23 customers and 9 open deals routed to their owners with notes; 14 removed as in sequence or not interested.
7. 150 scored: 31 Tier 1 (12 replies, 19 pricing or case-study clickers), 72 Tier 2, 47 Tier 3. 106 addresses verified, 4 catch-all in their own campaign.
8. 31 founder notes sent, 9 replies, 5 calls booked in week one. 72 Tier 2 connections and a two-step email loaded from separate inboxes. Top converting topics: pricing, inbox infrastructure, list building.
