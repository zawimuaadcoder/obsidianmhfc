---
name: pipeline-competitor-post-engagers
description: Pipeline.tech play. Reach the people who reacted to or commented on a competitor voice's LinkedIn post in the last 24 hours, while the problem is on their mind and the comment says which part of it they care about. Watches 3 to 6 competitors' company pages plus the founders, execs and creators who post for them, captures posts and engagers daily, tags each post with a topic class, qualifies in three gates, enriches through core with the LinkedIn URL as the key, tiers commenters above reactors, then pitches the switch on the post topic with a LinkedIn DM inside 48 hours and a two-step email to the engager and the buying seat. USE WHEN user says "/pipeline-competitor-post-engagers" OR "competitor post engagers" OR "competitor engagers play" OR "people engaging with competitor posts" OR "scrape competitor post likes" OR "switch outreach from competitor posts".
author: Pipeline.tech (https://pipeline.tech/plays/competitor-post-engagers)
version: 0.1.0
requires: pipeline-outbound-core
trigger: A reaction or comment on a competitor voice's post in the last 24 hours
outcome: A switch conversation on the post topic
category: social
channels: linkedin, email
tools: LinkedIn, Trigify, Apify, Teamfluence, Claude, Google Sheets, Ocean.io, Apollo, Attio, HubSpot, LeadMagic, Prospeo, MillionVerifier, BounceBan, Slack, HeyReach, EmailBison, Instantly
---

# Competitor Post Engagers

A competitor's posts pull in the people thinking about this exact problem today. By commenting or reacting they told you which part of it they care about, so the opener starts there and never mentions the act of watching. Pipeline.tech's book, The Outbound Playbook, lists LinkedIn engagement as the intent signal with the highest reply rates of any signal tool, because engaging with a post is a stated interest in the topic.

Load `pipeline-outbound-core` first. Where a step says "apply core", follow that section of the core skill.

## Inputs

Ask for these before step 1, and save them to `./pipeline-plays.config.json`:

1. The ICP in one paragraph: industries, headcount band, geography, the problem you solve.
2. The 3 to 6 competitors buyers name on sales calls.
3. The seat that buys: exact titles and functions, with the seniority floor.
4. Stack answers from core section 1, plus the real LinkedIn profile the DMs go out from.
5. The switch offer in one sentence, one proof point, and which customers may be named in writing.

## Steps

### 1. Pick the competitor voices
Tools: LinkedIn, Google Sheets, Claude
Flow:
- Competitor set | 3 to 6 competitors whose buyers match the ICP, the ones named on sales calls first | with: Claude | chips: named on calls, same buyer, same price band
- Voices per competitor | The company page plus the founders, execs and creators who post for it, found from the people tab and the last 30 days of posts | with: LinkedIn | chips: company page, founders, execs, creators
= Watch list | 10 to 30 profile URLs in a sheet with competitor name, voice type and date added, reviewed monthly | with: Google Sheets | chips: profile URL, competitor, voice type, added, reviewed

- Start with the 3 to 6 competitors buyers name on sales calls; more dilutes the capture and the report.
- For each, list the company page plus the people who post for it: founders, execs with an audience, creators on partner content. The last 30 days of posts show who actually posts.
- Store 10 to 30 profile URLs in a sheet with competitor name, voice type and date added. Review monthly: drop quiet voices, add new ones.

### 2. Capture posts and engagers daily
Tools: Trigify, Apify (option), Teamfluence (option), Claude, Google Sheets
Flow:
- New posts on the watch list | Every post from the last 24 hours with URL, text, date and the voice it came from | with: Trigify, Apify, Teamfluence | chips: post URL, text, date, voice
- Engagers per post | Every reaction and comment with the engager's LinkedIn URL, engagement type and comment text; comments weighted above reactions | with: Trigify, Apify, Teamfluence | chips: engager URL, reaction or comment, comment text
= Dedupe and tag | One row per post and person; a model tags each post with one topic class | with: Claude, Google Sheets | chips: launch, how-to, pricing, opinion, hiring, other

- Run the capture daily. Trigify first: it watches the profiles and returns posts and engagers with the engagement type. Apify or Teamfluence when the user already runs one.
- Store post URL, text, date, voice, engager LinkedIn URL, reaction or comment, comment text. Comments weigh more: a comment is a sentence about the topic, a reaction is a nod.
- Dedupe by post id and person. Three reactions on one competitor's posts is one row with three engagements, not three leads.
- A model tags each post with one topic class: launch, how-to, pricing, opinion, hiring, other. Hiring and other never drive copy.

### 3. Qualify in three gates
Tools: Claude, Ocean.io, Apollo, Attio, HubSpot (option)
Flow:
- Company gate | Competitor staff, partners, agencies and recruiters removed, then headcount, industry and location, and a yes or no ICP verdict from the website | with: Ocean.io, Apollo, Claude | chips: not competitor staff, headcount, industry, ICP verdict
- Persona gate | The titles that buy, not everyone who reacts; below the seat at an ICP account is kept as a path to the buyer | with: Claude | chips: buying title, below seat, out
- CRM gate | Not a customer, not an open deal, not in any sequence in 90 days | with: Attio, HubSpot | tag: core: exclusions

- Company first. Remove anyone employed by a competitor, a partner or agency of one, or a recruiter. Then headcount, industry and location with Ocean.io or Apollo, and a yes or no ICP verdict from the website.
- Persona second. Keep the titles from input 3. People below the seat at an ICP account stay flagged as the path to the buyer in step 4. Students and vendors are out.
- CRM third. Apply core: exclusions. Log what each gate removed and why.

### 4. Enrich and verify
Tools: LeadMagic, Prospeo, Apollo, MillionVerifier, BounceBan
Flow:
- Person by LinkedIn URL | Current title, company and work email, waterfall keyed on the profile URL | with: LeadMagic, Prospeo | tag: core: enrichment
- Buyer at the same account | When the engager sits below the buying seat, find the person in the seat at the same company | with: Apollo | chips: buying seat, same account
= Two-pass verification | Valid to the main campaign, catch-all to its own campaign | with: MillionVerifier, BounceBan | tag: core: verification

- The LinkedIn URL is the key. Apply core: enrichment with the profile URL as the lookup, never name plus company; engager headlines are often stale.
- When the engager is below the buying seat at an ICP account, find the buyer at the same account per core section 4 and attach them to the row. The engagement belongs to the account.
- Apply core: verification.

### 5. Tier and store
Tools: Claude, Attio, HubSpot (option)
Flow:
- Tier 1 | A commenter who holds a buying title at an ICP account | chips: comment, buying title, ICP | tag: high touch
- Tier 2 | A reactor in the buying seat at an ICP account, or a commenter below the seat with the buyer attached | chips: reaction, ICP, buyer attached
- Tier 3 | Acceptable fit, any engagement type | chips: acceptable fit | tag: email only
= Stack and store | Stack with other signals per core tiering; post URL, topic class, competitor and engagement type written to the CRM record | with: Claude, Attio, HubSpot | chips: post URL, topic class, competitor, engagement type

- Tier 1: a commenter with a buying title at an ICP account. Tier 2: a reactor in the buying seat at an ICP account, or a commenter below the seat with the buyer found. Tier 3: acceptable fit.
- Apply core: tiering. Two engagements on the same competitor inside 30 days, or an engagement plus another dated signal, moves the row up one tier.
- Write post URL, topic class, competitor, engagement type and date to the CRM record with the tier.

### 6. Write the switch pitch on the post topic
Tools: Claude
Flow:
- Topic to angle | Launch: how your approach compares on the thing they launched. How-to: the same job done simpler. Pricing: the cost of staying. Opinion: agree and extend | with: Claude | chips: launch, how-to, pricing, opinion
= Switch offer | A concrete reason to leave, required for Tier 1: migration done for them, a parallel run beside the incumbent, a buyout of the remaining term | with: Claude | chips: migration, parallel run, buyout, {TOPIC}, {COMPANY}

- Apply core: copy and send rules.
- Open on the topic, never on the competitor's post or the engagement. Name it the way a peer in that seat would.
- Launch post: how your approach compares on the thing they launched, one specific difference. How-to post: the same job done simpler. Pricing post: the cost of staying another year. Opinion post: agree with the point and extend it into what you do differently.
- Tier 1 requires a switch offer in the first message: migration done for them, a parallel run, or a buyout of the remaining term. Features alone do not move anyone off a vendor they already pay.
- Draft one email variant per topic class plus a threaded nudge for email 2, and one DM under 300 characters per topic. Show the user before upload. Variables: `{TOPIC}`, `{COMPANY}`, `{TITLE}`.

### 7. Multi-thread and launch
Tools: HeyReach, LinkedIn, EmailBison, Instantly (option), Slack, Attio
Flow:
- Day 0 | Connection request and DM to the engager from a real profile, inside 48 hours of the engagement or not at all | with: HeyReach, LinkedIn | chips: connection, DM, under 48 hours
- Day 3 | Two-step email to the engager and one or two colleagues in the buying seat, inside 7 days of the engagement | with: EmailBison, Instantly | chips: engager, 1 to 2 colleagues, under 7 days | tag: send
= Reply routing | Slack alert on reply with the post URL, topic class and competitor; stop on a reply, a booking or an open deal | with: Slack, Attio | chips: post URL, topic, competitor

- Day 0: a connection request with a short note and, on accept, a DM on the topic, from a real person's profile through HeyReach. Inside 48 hours of the engagement or skip the DM.
- Day 3: a two-step email to the engager plus one or two colleagues in the buying seat, from this play's own inbox set, email 1 inside 7 days of the engagement.
- Slack on every reply with the post URL, topic class and competitor. Stop on a reply, a booking or an open deal.

### 8. Report
Tools: Attio, Slack
Flow:
= Weekly by competitor voice and topic class | Engagers captured, qualified rate, connection accept rate, replies, meetings | with: Attio, Slack | chips: by voice, by topic

- Weekly: engagers captured, qualified rate, connection accept rate, replies, meetings, split by competitor voice and topic class, against the cold baseline.
- After a month, cut voices whose engagers rarely pass the gates and lean the copy toward the topics that book.
- Apply core: credits and handoff.

## Guardrails

- Never say you saw them engage. No "saw your comment", no "noticed you liked".
- Skip posts about layoffs, personal news or grief, and every engager on them.
- Competitor staff are never contacted, nor their partners or agencies.
- One person at most once per 60 days across all social plays.
- Scope: this play is engagers on posts by competitor voices (their company page, founders, execs, creators who post for them). Engagers on your own, your team's or chosen creators' posts belong to Content Engagement; posts about your brand, competitors or the category pain written by third parties belong to Brand and Keyword Mentions.
- DM window 48 hours, email window 7 days. An older engagement is stored for stacking, never named in copy.

## Example run

User: "/pipeline-competitor-post-engagers for our sales engagement platform, B2B SaaS 50 to 500 people in North America, buyers VP Sales and Head of RevOps, competitors the four we lose to most"

1. Asked for the four competitors and the switch offer (migration in 10 business days plus a parallel run); confirmed Trigify, Attio, EmailBison, HeyReach and Slack.
2. Watch list: 4 company pages plus 17 people, 21 voices.
3. Week one: 46 posts, 2,140 engagements (1,880 reactions, 260 comments), 1,712 people; 9 launch, 14 how-to, 3 pricing, 12 opinion, 5 hiring, 3 other.
4. Gates: 214 removed as competitor staff, partners or recruiters; 611 at ICP-fit companies; 188 in the buying seat plus 97 below it; 23 out at the CRM gate; 262 through.
5. 231 emails found by LinkedIn URL, 84 buyers attached to below-seat engagers; 289 valid, 14 catch-all in their own campaign.
6. 31 Tier 1, 143 Tier 2, 88 Tier 3.
7. 174 connection requests inside 48 hours, 71 accepted, 64 DMs. 303 addresses loaded into "Competitor Engagers, November", four topic variants approved.
8. First weekly read: 19 replies, 7 interested, 4 meetings, 3 from how-to and pricing posts by one competitor's founder.
