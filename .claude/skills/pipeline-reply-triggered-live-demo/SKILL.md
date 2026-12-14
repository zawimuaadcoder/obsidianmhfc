---
name: pipeline-reply-triggered-live-demo
description: Pipeline.tech play. When the product can demonstrate itself, the yes reply fires the product instead of a calendar. A webhook catches the positive reply, enriches the phone number if needed, triggers the product's API within five minutes (the agent calls, the generator builds, the audit runs), and the output goes back in the same thread with three bullets and a soft ask. Measures product touches, not replies. USE WHEN user says "/pipeline-reply-triggered-live-demo" OR "reply-triggered demo" OR "live demo play" OR "the product calls them" OR "reply yes and the agent calls" OR "product as the demo".
author: Pipeline.tech (https://pipeline.tech/plays/reply-triggered-live-demo)
version: 0.1.0
requires: pipeline-outbound-core
trigger: A yes reply when the product can demo itself
outcome: The product calls them within 5 minutes
category: send-reply
channels: email, call
tools: Claude, Google Maps, Serper, Ocean.io, Apollo, LeadMagic, Prospeo, BlitzAPI, MillionVerifier, BounceBan, EmailBison, Instantly, Attio, n8n, Product API, Slack, Phone, Calendly
---

# Reply-Triggered Live Demo

A calendar link asks the prospect to do work before they have seen anything. When the product can act on a phone number, an email, a domain or a URL on its own, the yes reply should fire the product, not a booking page. An AI voice agent client ran this for two and a half months: the prospect replies yes, the agent calls within five minutes, and the demo is the product.

Load `pipeline-outbound-core` first. Where a step says "apply core", follow that section of the core skill.

## Inputs

Ask for these before step 1, and save them to `./pipeline-plays.config.json`:

1. What the product does from one input with nothing else from the prospect: a call to a number, a sample site from a URL, an audit on a domain, a report from their data.
2. The product API: endpoint, auth, the input field, what it returns and how long it takes.
3. Verticals as exact business types, the regions, and the calling hours in each.
4. Stack answers from core section 1, the Slack channel, and the rep who reviews text output.

## Steps

### 1. Confirm the product qualifies
Tools: Claude
Flow:
- One input, zero setup | The product acts on a phone number, an email, a domain or a URL with nothing from the prospect | with: Claude | chips: voice agent calls, site generator builds, audit runs, sample report
= Fit verdict in writing | What fires, what the prospect receives, how long it takes, what a failure looks like | chips: input, output, minutes to deliver, failure mode

- The test: can the product do something real for the prospect from one field you already hold? If the prospect has to install, connect or fill anything first, run a different play.
- Write down input, output, time to deliver and what a failed run looks like. Never promise five minutes if the product takes thirty.
- Text output (a site, an audit, a report) needs a human review before it goes out. Decide now who reviews it.

### 2. Build the list by vertical
Tools: Google Maps, Serper, Ocean.io, Apollo, LeadMagic, Prospeo, BlitzAPI, MillionVerifier, BounceBan
Flow:
- Businesses where the demo lands | Clinics, law firms, trades, local services, small SaaS; one list per vertical, owner or ops lead | with: Google Maps, Serper, Ocean.io, Apollo | chips: owner, ops lead, vertical, region
- Email waterfall plus a direct dial | Each vendor only sees what the one before it missed; a mobile or direct dial where the demo is a call | with: LeadMagic, Prospeo, BlitzAPI | tag: core: enrichment
- Two-pass verification | Valid to the main campaign, catch-all to its own | with: MillionVerifier, BounceBan | tag: core: verification

- Local businesses come from Google Maps and Serper, SaaS and larger firms from Ocean.io and Apollo. One list per vertical. Apply core: lists and exclusions.
- The contact is the owner or the ops lead. For an AI voice agent client, personal injury law was the hottest vertical; in a dental clinics campaign the office manager answered as often as the owner.
- Apply core: enrichment, plus a direct dial or mobile pass where the demo is a call. A contact with no number stays on the list with a flag.
- Apply core: verification.

### 3. Write the copy: the offer is the demo
Tools: Claude
Flow:
- Email 1, the demo as the offer | Reply yes and our agent calls you in five minutes; reply yes and we build your sample site today | with: Claude | chips: {VERTICAL}, {CITY}, {PRODUCT_NUMBER}
- Two variants | With the product's phone number in the email and without it | with: Claude | tag: number vs no number
= Email 2, threaded nudge | Same thread, under 50 words, the demo restated in one line | with: Claude

- Apply core: copy and send rules. The offer is the demo, not a meeting: "reply yes and our agent calls you in five minutes", "reply yes and we build your sample site today". Under 50 words, no link in email 1.
- Two variants. A carries the product's own phone number; B has no number and only asks for the yes. An AI voice agent client ran both: no number produced more positive replies; the number produced more inbound calls a day and far higher intent, callers who stayed on the line for minutes and asked to meet the team.
- Avoid the word "AI" in the subject and first line; it trips filters. Say what happens: "it calls you back".
- Email 2 is a threaded nudge, one line restating the demo. Show drafts before upload.

### 4. Launch one campaign per vertical
Tools: EmailBison, Instantly (option), Attio
Flow:
= One campaign per vertical, two variants each | Own inbox set, recipient's business hours, written to the CRM with play and variant | with: EmailBison, Instantly, Attio | tag: send

- Apply core: send rules. One campaign per vertical, split evenly between the two variants, from its own inbox set.
- Send inside the calling window from the inputs; a yes at 11 pm must not fire a call at 11:05.
- Write every contact to the CRM with play name, vertical, variant and date.

### 5. The yes fires the product
Tools: n8n, Claude, LeadMagic, Prospeo, BlitzAPI, Product API, Slack
Flow:
- Catch the yes | A webhook from the sending tool or a polling pass every two minutes; interested only, nothing else fires | with: n8n, Claude | tag: core: reply routing
- Enrich at reply time | The reply's own signature read first, then the phone waterfall if the row has no number | with: LeadMagic, Prospeo, BlitzAPI | chips: mobile, direct dial, signature
- Trigger within 5 minutes | Product API called with the one input; the agent calls, the generator builds, the audit runs | with: Product API, Slack | chips: triggered at, completed at, result URL
= Output back in the same thread | Three bullets on what the demo showed and a soft ask; text output waits for a human review | with: Claude, Slack

- Catch the positive reply with a webhook from the sending tool, or a polling pass every two minutes. Classify it with the Reply Routing play's classifier and apply core: CRM and alerts. Only `interested` fires.
- If the demo is a call and the row has no number, read the signature, then run the waterfall. Nothing inside three minutes: a rep asks in the thread and the clock restarts when the number arrives.
- Call the product API with the one input. Log triggered time, completed time and result URL on the CRM record, and post a Slack card.
- Text output never goes out without a human review. The reviewer approves or edits in Slack, then the reply goes back in the same thread: three bullets on what the demo showed and a soft ask for 15 minutes.

### 6. Follow up on the demo, not the reply
Tools: Phone, Calendly, Attio, Slack
Flow:
- Demo connected | Call answered, site opened or report viewed: a rep follows up the same day with two or three touches | with: Phone, Calendly | tag: same day
- Demo missed | One retry the next business day, then a dated recall on the CRM record | with: Attio, Slack | tag: one retry

- If the demo connected (call answered, site opened, report viewed), a rep calls and emails the same day, two or three touches.
- If not, one retry the next business day inside calling hours, then a dated recall. Never a third automatic attempt.
- Inbound calls to the product's number count as connected demos even without a reply.

### 7. Measure product touches, not replies
Tools: Attio, Slack
Flow:
= Weekly read by vertical and by variant | Sent, yes replies, demos triggered, demos completed, inbound calls, viewed, meetings; number and no number side by side | with: Attio, Slack

- Weekly: sent, yes replies, demos triggered, demos completed, inbound calls, outputs viewed, meetings, by vertical and by variant. Positive replies are the wrong KPI here; optimizing for them produces a thin stream of lukewarm leads who forget to answer once you send the number.
- Expect a worse contact-to-lead ratio than a plain offer. Cut verticals where demos trigger but never complete.
- Log whether each meeting came from the agent, the thread or the website.
- Apply core: credits and handoff.

## Guardrails

- Never auto-call or auto-build without the yes. A question or an objection goes to a human.
- Respect calling hours and consent rules in the prospect's region. A yes outside the window fires at the start of the next one.
- A demo that fails returns an apology from a human within the hour.
- The product output never carries the Pipeline.tech credit.
- One campaign per vertical, nothing else on the same domain in the same month.

## Example run

User: "/pipeline-reply-triggered-live-demo for an AI receptionist that calls back missed leads; verticals are dental clinics, personal injury law firms and HVAC contractors in Texas and Florida"

1. Product qualifies: takes a phone number, calls within 90 seconds. Promise set to five minutes. EmailBison plus n8n plus Attio plus Slack.
2. 4,120 businesses from Google Maps and Serper, 3,610 after exclusions, 2,205 verified valid, 1,480 with a direct dial or mobile, 118 catch-all in their own campaigns.
3. Two variants per vertical plus one threaded nudge, approved after one round.
4. Six campaigns live, 2,205 contacts, started Monday.
5. Week three: 61 yes replies, 58 demos triggered, 49 calls answered. The number variant also produced 34 inbound calls with no reply at all.
6. Same-day follow-up on 49 connected demos and 34 inbound callers, 27 meetings booked, 14 of them personal injury law.
7. No-number variant 1.9% yes rate, number variant 1.2% but 2.3x the meetings once inbound calls were counted. Scaled law firms, cut HVAC.
