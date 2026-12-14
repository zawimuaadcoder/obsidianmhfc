---
name: pipeline-film-it-for-you
description: Pipeline.tech play. Cold email where the CTA asks permission to film a two-minute personal video for the prospect's company, opening with two named peer customers in the same sub-vertical. Picks the lane, builds the lookalike list, writes the two-step sequence, launches one campaign per sub-vertical, then records and sends the video inside one business day of every yes. USE WHEN user says "/pipeline-film-it-for-you" OR "film it for you play" OR "video CTA campaign" OR "can I film a video CTA" OR "personal video outreach" OR "peer proof video play".
author: Pipeline.tech (https://pipeline.tech/plays/film-it-for-you)
version: 0.1.0
requires: pipeline-outbound-core
trigger: A sub-vertical with two recognisable peer customers
outcome: A yes that asks you to make something for them
category: send-reply
channels: email, linkedin
tools: Ocean.io, Apollo, Claude, LeadMagic, Prospeo, MillionVerifier, BounceBan, EmailBison, Instantly, HeyReach, Tella, Loom, Slack, Attio, Calendly
---

# Film-It-For-You

Most cold emails ask the prospect for something: a call, a reply, fifteen minutes. This play asks permission to make something for them, a two-minute video of their own product with your workflow inside it, and the yes comes easily because it costs them nothing. For a screen-recording software client, 7 of 7 real positives replied to that CTA, 5 of 7 on the first email and 3 of 7 to an opener that named two peer customers.

Load `pipeline-outbound-core` first. Where a step says "apply core", follow that section of the core skill.

## Inputs

Ask for these before step 1, and save them to `./pipeline-plays.config.json`:

1. The ICP in one paragraph, including the team where the product lives (support, implementation, CS ops).
2. The customer list, each customer's sub-vertical, and whether there is written permission to name them.
3. The one-link workflow in one sentence, the way a customer says it on a call.
4. Who records the videos, with which tool, and the booking link. That person owns the step 5 deadline.
5. Stack answers from core section 1.

## Steps

### 1. Pick the lane
Tools: Claude, Attio
Flow:
- Group customers by sub-vertical | Cluster the customer list by the buyer's own label: technical SaaS, online health clinic, consumer finance app, never just software | with: Claude, Attio | chips: sub-vertical, named customers, permission
= Lane qualifies with two names | A sub-vertical moves forward only when two or three customers in it read as peers to the prospect and have agreed in writing to be named | chips: lane, peer 1, peer 2, workflow sentence

- Group the customer list by sub-vertical, using the buyer's own label. "Technical B2B SaaS" and "online health clinic" are lanes; "software" is not. If the lookalike or pain-qualified-segments play has run, take the sub-verticals from there.
- A lane qualifies when two or three customers in it read as peers to the prospect, each with written permission to be named. One name is a reference; two is a pattern their peers have already chosen.
- Write one sentence per lane on the workflow as the peers run it. It becomes the middle of email 1.

### 2. Build the list and enrich
Tools: Ocean.io, Apollo, Claude, LeadMagic, Prospeo, MillionVerifier, BounceBan
Flow:
- Lookalikes from the peers | Seed each lane with its named customers, expand to companies that look like them, qualify every account from its own website | with: Ocean.io, Apollo, Claude | chips: seed, lookalike, ICP verdict | tag: core: lists
- Three to five roles per account | The people who live in the workflow: head of support, head of implementation, support ops, head of CS | with: Apollo, Ocean.io | chips: support, implementation, CS ops
- Enrich and verify | Email waterfall, then two verifiers, catch-all to its own campaign | with: LeadMagic, Prospeo, MillionVerifier, BounceBan | tag: core: enrichment and verification

- Seed each lane with its named customers and expand to lookalikes. Apply core: lists. Qualify each account from its own website before any paid lookup.
- Apply core: exclusions. A customer receiving a peer-proof email about its own peers is the worst reply this play can produce.
- Find three to five people per account where the workflow lives: head of support, head of implementation, support operations, head of CS, or whatever the product touches. Use title keyword variations rather than seniority filters; the queue owner is often a senior manager, not a VP.
- Apply core: enrichment. Apply core: verification.

### 3. Write the copy
Tools: Claude
Flow:
- Email 1: peers then workflow then ask | Two named peer customers in the same lane, one sentence on the one-link workflow, then the ask to film a 2-minute video for {COMPANY} | with: Claude | chips: {PEER_1}, {PEER_2}, {COMPANY}, {WORKFLOW} | tag: under 55 words
- Email 2: threaded nudge | One detail the first email left out, then the same ask in fewer words | with: Claude | tag: threaded
= Subjects per core | Lowercase, one to four words, a merge variable in every option | with: Claude | chips: {COMPANY} support video, {COMPANY} ticket loop

- Apply core: copy and send rules. Body under 55 words, no link in email 1; the video link only travels in a reply.
- Email 1 has three parts in a fixed order. Open with the peers: "{PEER_1} and {PEER_2} both use this for {WORKFLOW_SHORT}". One sentence on the workflow: the one link, what the customer does with it, what lands back. Then the ask, which never changes: "Can I film a 2-minute video for {COMPANY} showing how that would work?" Naming their company makes it something built for them, not a demo.
- Email 2 is the threaded nudge: one detail email 1 left out (nothing to install, hours the peer team saves), then "Glad to film it for {COMPANY}, want one?"
- One variant per lane; the CTA is identical everywhere so the result reads clean. Without written permission the opener becomes "two support teams in {SUB_VERTICAL}", which works less well. Show the user both emails and the subject block before upload.

### 4. Launch one campaign per sub-vertical
Tools: EmailBison, Instantly (option), HeyReach
Flow:
= One campaign per lane | Each sub-vertical sends from its own inbox set with its own peer names; LinkedIn connection on day one for the senior roles | with: EmailBison, Instantly, HeyReach | chips: lane, inbox set, {PEER_1}, {PEER_2} | tag: send

- Apply core: send rules. One campaign per lane, never mixed: peer names only mean something inside their lane, and step 6 reads yes rate per lane.
- Upload leads with `{COMPANY}`, `{PEER_1}`, `{PEER_2}`, `{WORKFLOW}` and `{SUB_VERTICAL}`. Step 2 goes three business days after step 1; LinkedIn connection on day one for heads of support and CS.
- Stop the sequence for anyone who replies, books or opens as a deal.

### 5. The yes is the trigger: film within one business day
Tools: Tella, Loom (option), Claude, Calendly
Flow:
- Record the video | Their website or product on screen, their name said out loud, one workflow end to end, one next step, under 2 minutes 30 | with: Tella, Loom | chips: their product, their name, one workflow, one next step | tag: within one business day
- Reply in the thread | Video link plus two or three concrete times; a question reply gets the answer and the video | with: Claude, Calendly | tag: never a bare booking link

- A yes, a "sure", or a question about how it works all start the same clock: the video goes out within one business day. The reply cost them nothing and is as easy to forget.
- Record with their website or product in frame. Say their name and company in the first five seconds, show the one workflow from email 1 end to end, finish with one next step. Under two minutes thirty, no slides.
- Reply in the same thread: one line, the link, two or three specific times. Never a bare booking link; they said yes to a video, not a calendar.
- A question reply ("where is the recording stored?") gets the answer in the first line and the video anyway. A referral reply gets the video addressed to the new person, original recipient kept on the thread.

### 6. Route and measure
Tools: Slack, Attio
Flow:
- Route every reply | Positives to the reply-routing play, a Slack alert with the thread and the recording deadline, every contact and video on the CRM | with: Slack, Attio | tag: core: CRM and alerts
= Read per lane | Yes rate, videos sent on time, videos watched, meetings from videos; the video is the demo so watched and booked are the numbers | with: Attio | chips: yes rate, filmed on time, watched, booked

- Apply core: CRM and alerts. Positives go to the reply-routing play; the Slack alert carries the thread, lane, recorder and deadline. Log each contact with lane, replying step, video sent date, and watched or not.
- Weekly, per lane: sent, reply rate, "yes, film it" rate, videos sent on time, videos watched, meetings from videos. The video is the demo, so a strong yes rate with a weak watch rate is a video problem, not a copy problem. A weak yes rate means the peer names did not land: back to step 1.
- Apply core: credits and handoff.

## Guardrails

- Never send a generic video. If it does not show their product and say their name, record again. Never promise a video and send a deck or a booking link.
- Peer customers are named only with written permission, per name. Without it the opener is "two support teams in {SUB_VERTICAL}"; a logo on the website is not permission.
- Keep the video under two minutes thirty. Say two minutes and mean it.
- The video link never appears in email 1 or 2, only in a reply to a yes.

## Example run

User: "/pipeline-film-it-for-you for our screen recording tool, buyers are support and implementation teams at B2B SaaS 50 to 1,000 people, we have named customers in productivity software and online health clinics"

1. Two lanes confirmed with written permission for two names each, one workflow sentence per lane, Tella for recording, EmailBison plus HeyReach plus Attio.
2. 6 seeds expanded to 1,120 lookalike accounts, 640 passed the ICP read, 31 excluded. 2,260 contacts, 1,490 verified valid, 88 catch-all in their own campaigns.
3. One email 1 per lane, one threaded nudge each, a 24-option subject block per lane. Approved on the first read.
4. Two campaigns launched Monday from separate inbox sets, 210 LinkedIn connections sent.
5. Four weeks in: 1,490 sent, 19 interested, 17 of them a yes or a question to the video CTA, 13 on step 1. 17 videos recorded, 16 inside one business day. Yes rate 1.6% in productivity software, 0.9% in health clinics.
6. 14 of 17 videos watched, 9 meetings booked, 6 from the productivity lane.
