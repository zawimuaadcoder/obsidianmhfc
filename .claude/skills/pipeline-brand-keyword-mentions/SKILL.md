---
name: pipeline-brand-keyword-mentions
description: Pipeline.tech play. Turn public posts about your brand, your competitors or the category pain you solve into conversations, starting with a useful public reply from a real person. Defines brand, competitor and category-pain keyword sets with an exclusion list, captures matching posts with their authors and engagers daily, classifies each post by type and sentiment with a model, routes negative brand mentions to support, replies publicly first, then enriches the author and engagers, tiers them and runs a connection and DM for Tier 1 and a two-step email on the post topic for the rest. USE WHEN user says "/pipeline-brand-keyword-mentions" OR "brand mentions play" OR "keyword mentions" OR "social listening outreach" OR "competitor mention outreach" OR "who is talking about us" OR "reach people posting about our category".
author: Pipeline.tech (https://pipeline.tech/plays/brand-keyword-mentions)
version: 0.1.0
requires: pipeline-outbound-core
trigger: A public post naming your brand, a competitor or a category pain phrase
outcome: Public reply first, then enriched outreach
category: social
channels: linkedin, email, call
tools: LinkedIn, Trigify, Apify, Teamfluence, Serper, Claude, Google Sheets, Slack, Ocean.io, Apollo, Attio, HubSpot, LeadMagic, Prospeo, MillionVerifier, BounceBan, HeyReach, Phone, EmailBison, Instantly
---

# Brand and Keyword Mentions

Someone discussing your category, your competitor or you in public is warmer than any cold list, because they raised the topic themselves where their peers can see. The first move is a useful public reply from a real person, since that thread is public proof that you know the problem. The private follow-up two days later is then a continuation, not an interruption.

Load `pipeline-outbound-core` first. Where a step says "apply core", follow that section of the core skill.

## Inputs

Ask for these before step 1, and save them to `./pipeline-plays.config.json`:

1. The ICP in one paragraph: industries, headcount band, geography, the problem you solve, who owns it.
2. Brand, product and founder names, and the three to five competitors that come up on sales calls.
3. Who replies publicly, with LinkedIn profile URLs and the hours they cover.
4. Stack answers from core section 1, plus one resource per category pain (a post, a template, a short video) shareable without a form.

## Steps

### 1. Define the keyword sets and the exclusion list
Tools: Claude, Google Sheets
Flow:
- Brand set | Company, product, common misspellings and founder names | with: Claude, Google Sheets | chips: company, product, misspellings, founders
- Competitor set | Each competitor name paired with alternative, vs, switching from and anyone using | with: Claude, Google Sheets | chips: alternative, vs, switching from, anyone using
- Category pain set | 5 to 10 phrases in the words buyers use on calls, not the words on your website | with: Claude | chips: 5 to 10 phrases, buyer language
= Exclusion list | Listicles, roundups, job posts, your own team, competitor staff and partners; a model expands and reviews every set monthly | with: Claude, Google Sheets | tag: monthly review

- Write three sets in a sheet. Brand: company, products, misspellings people actually type, founder names. Competitors: each name alone and paired with "alternative", "vs", "switching from" and "anyone using". Category pain: 5 to 10 phrases from call transcripts, in the buyer's words.
- Write the exclusion list next to them: listicle and roundup patterns, job posts, your own team, competitor employees, known partners. The classifier in step 3 reads it.
- Monthly, a model proposes additions and retirements from the posts captured since the last review; the user approves every change.

### 2. Capture posts, authors and engagers daily
Tools: Trigify, LinkedIn, Apify (option), Teamfluence (option), Serper (option), Google Sheets
Flow:
- LinkedIn keyword feed | Every post matching a set, with its author, captured each morning | with: Trigify, LinkedIn, Apify, Teamfluence | chips: post URL, text, date, author
- Engagers per post | Everyone who reacted or commented on each kept post, with the reaction or comment itself | with: Trigify, Apify | chips: reaction, comment, profile URL
- Beyond LinkedIn | Searches across X, Reddit and blogs for the same sets, weekly or daily by volume | with: Serper | tag: option

- Run the three sets as daily keyword feeds in Trigify; Apify or Teamfluence cover the same job on LinkedIn if the user already has one. Serper searches X, Reddit and blogs with the same sets.
- For every post store the URL, text, date, author, and each engager with what they did: reaction type or comment text. The comment is often the real signal, so never store only a count. One row per post and one per engager, keyed to the post URL.

### 3. Classify every post
Tools: Claude, Slack
Flow:
- Model classification | Brand mention split by sentiment, competitor complaint or switching intent, category pain, or noise; excluded authors dropped | with: Claude | chips: positive, negative, neutral, complaint, switching, category pain, noise
= Negative brand mention | Routed to the owner as a support matter with the post and the author, and never enters outreach | with: Slack | tag: support not lead

- A model reads each post against the exclusion list and labels it: brand mention (positive, negative or neutral), competitor complaint or switching intent, category pain, or noise. Noise and excluded authors are dropped and logged.
- A negative brand mention goes to the owner in Slack with the post and author. It is handled as support by whoever owns that relationship and never loaded into a sequence.
- Store classification and sentiment on the post row; engagers inherit both.

### 4. Public reply first, from a human
Tools: Slack, LinkedIn, Claude
Flow:
- Slack post per kept mention | Post text, classification, author and a suggested angle for the reply | with: Slack, Claude | chips: classification, angle, author, post URL
= A named person replies in the thread | From their real profile within hours: helpful, specific, no pitch, no argument; the reply is logged with the post | with: LinkedIn | tag: human only

- Every kept post lands in a Slack channel with the classification, the author and a one-line suggested angle: a question to answer, a resource that fits, or a detail worth adding.
- A named person from the inputs replies in the thread from their own profile within hours, while the post is live. The reply answers or adds something specific, never pitches and never argues; when a mention gets a fact wrong, the correction is one calm sentence or nothing.
- Log the reply text and time on the post row. Nothing private goes out until it is filled.

### 5. Enrich the author and the engagers
Tools: Ocean.io, Apollo, Claude, LeadMagic, Prospeo, MillionVerifier, BounceBan
Flow:
- ICP check | Headcount, industry and location on the author's and each engager's company, then a yes or no verdict from the website | with: Ocean.io, Apollo, Claude | tag: core: exclusions
- Map to the buying seat | When the author is not the buyer, find the person who owns the problem at the same account | with: Apollo, Claude | chips: author, buying seat, same account
= Email waterfall and two-pass verification | Work address for every kept person, checked twice | with: LeadMagic, Prospeo, MillionVerifier, BounceBan | tag: core: enrichment and verification

- Resolve each author and engager to a company, check headcount, industry and location, and get a yes or no ICP verdict from the website. Apply core: exclusions.
- When the author is not the buyer, keep them as the conversation and map the account to its buying seat per core section 4. The author gets the reply and the DM; the buyer gets the email.
- Apply core: enrichment, then core: verification.

### 6. Tier and route
Tools: Claude, Attio, HubSpot (option), Slack
Flow:
- Tier 1 | Author of a competitor complaint or category-pain post at an ICP account: connection and DM on day 2 from the person who replied, a call if they answer | with: Slack, Attio | chips: author, ICP account, day 2, call on reply | tag: high touch
- Tier 2 | Engagers at ICP accounts, plus the mapped buyer: DM or two-step email on the topic | with: Attio | chips: engagers, mapped buyer, topic
- Tier 3 | Acceptable fit, email only | with: Attio | tag: at volume
= Write to the CRM | Keyword set, classification, sentiment, post URL, public reply and tier on every person | with: Attio, HubSpot | chips: keyword set, sentiment, post URL, tier

- Tier 1: the author of a competitor complaint or category-pain post at an ICP account. The person who replied publicly sends the connection and DM on day 2, and calls if they answer.
- Tier 2: engagers at ICP accounts and the mapped buyer. HeyReach DM or two-step email on the post topic.
- Tier 3: acceptable fit, email only.
- Write every person to the CRM with play name, keyword set, sentiment, post URL, public reply and tier.

### 7. Write and launch
Tools: Claude, HeyReach, EmailBison, Instantly (option), Phone
Flow:
- Continue the thread | Every private message picks up the topic of the public post, never your product | with: Claude | chips: {POST_TOPIC}, {COMPETITOR}, {PAIN_PHRASE}, {RESOURCE}
- Three angles by class | Competitor complaint gets your take on the problem; category pain gets a resource; positive brand mention gets a thank-you and nothing else | with: Claude | tag: variants
= Launch from its own inbox set | Tier 1 DM on day 2 and a call on reply; Tier 2 and 3 email from day 2, stop on a reply, a booking or an open deal | with: HeyReach, EmailBison, Instantly, Phone | tag: send

- Apply core: copy and send rules.
- Every private message continues the public thread: name their point, add one thing the public reply did not cover, make one ask. Three variants by class. A competitor complaint gets your take on the problem behind it; the switch offer comes only after they reply. A category-pain post gets the matching resource, no form. A positive brand mention gets a thank-you and nothing else unless they ask.
- Never "I saw you mentioned us" on anything negative; the public reply is why you are in touch.
- Show the three variants plus one threaded nudge to the user before upload. Upload with `{POST_TOPIC}`, `{COMPETITOR}`, `{PAIN_PHRASE}`, `{RESOURCE}`; sends start on day 2 from the play's own inbox set. Stop on a reply, a booking or an open deal.

### 8. Report
Tools: Attio, Slack, Claude
Flow:
= Weekly read by keyword set and sentiment | Posts captured, kept, replied publicly, Tier 1 count, DM and email reply rate, meetings; noisy phrases retired and buyer phrases added | with: Attio, Slack, Claude

- Weekly, by keyword set and sentiment: posts captured, kept, replied publicly, Tier 1 count, DM and email reply rate, meetings.
- Retire phrases whose posts are mostly noise and add the ones buyers actually use; both feed the monthly review in step 1.
- Apply core: credits and handoff.

## Guardrails

- The public reply comes before any private touch. No DM, email or call until the reply is logged on the post.
- A negative brand mention is a support issue, not a lead. It goes to the owner and never into a sequence.
- Never argue in public and never pitch in the public reply. It helps or it stays unwritten.
- One person at most once per 60 days across all social plays.
- Scope: third-party posts about your brand, your competitors or the category pain, by people who are not you and not the competitor. Engagers on competitor voices' posts belong to Competitor Post Engagers, engagers on your own or your creators' posts to Content Engagement, review-site and stack data to Competitor Complaints.

## Example run

User: "/pipeline-brand-keyword-mentions for our outbound agency, B2B SaaS 50 to 500 people in the US, five competitors, two of us can reply publicly"

1. 6 brand terms, 25 competitor phrases, 8 category-pain phrases, a 14-pattern exclusion list; confirmed Trigify, Ocean.io, Attio, HeyReach, EmailBison and Slack.
2. Month one: 1,140 posts captured, 612 on LinkedIn and 528 across X, Reddit and blogs; 3,870 engagers stored with reaction or comment.
3. 41 brand mentions (29 positive, 8 neutral, 4 negative routed to the owner), 96 competitor complaints or switching intent, 203 category pain, 800 noise or excluded.
4. 340 posts to Slack, 318 replied publicly, median 3 hours; 22 skipped as too old or already answered.
5. 97 authors and 412 engagers at ICP accounts after exclusions; 38 accounts mapped to a buying seat; 489 addresses found, 441 verified valid, 23 catch-all in a separate campaign.
6. 71 Tier 1 authors, 450 Tier 2, 118 Tier 3; all written to Attio with keyword set, sentiment and post URL.
7. Three variants approved; 71 DMs on day 2, 31 replies, 9 calls; 568 emails, 61 replies; 14 meetings booked.
8. Retired 2 pain phrases that pulled job posts, added 3 that appeared in 40 kept posts.
