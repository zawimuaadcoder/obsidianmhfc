---
name: pipeline-org-chart-qualifier
description: Pipeline.tech play. Qualify a company by the job titles it employs instead of its industry tag. Names the two to five tell-tale titles that prove the need for your offer, expands each into 20 to 30 keyword variations, runs them as an organization-level filter in a people database, collects the companies behind the matches, checks fit from the website, then builds four to eight persona lanes around the title holder and launches one campaign per lane. USE WHEN user says "/pipeline-org-chart-qualifier" OR "org chart qualifier" OR "qualify by job title" OR "find companies that employ a [title]" OR "organization title filter" OR "who employs a head of clinical education".
author: Pipeline.tech (https://pipeline.tech/plays/org-chart-qualifier)
version: 0.1.0
requires: pipeline-outbound-core
trigger: A tell-tale job title that proves the need
outcome: Qualify by who they employ, not by industry tag
category: foundation
channels: email, linkedin
tools: Claude, Apollo, Ocean.io, AI Ark, LinkedIn, Sales Navigator, Firecrawl, Google Sheets, LeadMagic, Prospeo, MillionVerifier, BounceBan, EmailBison, Instantly, HeyReach, Attio, Slack
---

# Org-Chart Qualifier

Some needs show up as a job title before they show up anywhere else. A Director of Clinical Education means courses for clinicians, a Head of Partnerships means a channel, a RevOps Manager means a sales stack, a Community Manager means a community. Search for the title, collect the companies behind it, and the list is qualified by what each company actually does.

Load `pipeline-outbound-core` first. Where a step says "apply core", follow that section of the core skill.

## Inputs

Ask for these before step 1, and save them to `./pipeline-plays.config.json`:

1. The ICP in one paragraph: headcount band, geography, the problem you solve, who owns it. If the user has an ICP file, read it.
2. The offer in one sentence, one proof point, and the pain it removes. The tell-tale titles come from the pain, not the product.
3. Stack answers from core section 1, plus which people database supports an organization-level title filter. Apollo is the default.
4. A headcount cap; without one a title search returns the enterprise end of every market first.

## Steps

### 1. Name the tell-tale titles
Tools: Claude
Flow:
- Two to five titles | Each title is a job that only exists when the company has the need you solve | with: Claude | chips: title, what it proves, function it sits in
= Variations per title | 20 to 30 keyword variations each: canonical, informal, legacy, regional, abbreviation | with: Claude | chips: canonical, informal, legacy, regional

- With the user, list two to five titles whose existence proves the need, and write what each proves: "Director of Clinical Education" proves the company trains clinicians and runs courses. If a title could exist at a company that does not need you, drop it.
- Expand each title into 20 to 30 keyword variations: canonical, the informal form people type on LinkedIn, the legacy name, regional spellings, the abbreviation. Volume hides in the messy variants, so "Clinical Educator" and "Clinical Ed" count.
- Keep one row per variation with its parent title and what it proves; it is the filter for step 2 and the angle source for step 4.

### 2. Collect the companies behind the titles
Tools: Apollo, Ocean.io (option), AI Ark (option), LinkedIn, Sales Navigator (option), Google Sheets
Flow:
- Organization title filter | Paste the variations into the organization job titles filter so the result is companies that employ the title, headcount and location on top | with: Apollo | chips: variations, headcount band, location
- People search grouped by company | Run the same variations as a people search and group the rows by domain | with: Ocean.io, AI Ark | tag: option
- Manual check | Search the title on LinkedIn for 20 to 30 companies to confirm the filter finds real seats, not keyword noise | with: LinkedIn, Sales Navigator | tag: spot check
= One row per company | Domain, matched title, count of people holding it, source; the people are not kept yet | with: Google Sheets | chips: domain, matched title, function headcount, source

- In Apollo, paste every variation into the organization job titles filter, add the headcount band and geography, and leave industry blank. Export the companies, not the people.
- With Ocean.io or AI Ark, run the variations as a people search grouped by domain. Apply core: lists.
- Search the title on LinkedIn by hand for 20 to 30 companies. Under 8 in 10 real seats means the variations are too loose; cut the noisy ones and rerun.
- Write one row per company: domain, matched title, how many people hold it, source. Four clinical educators mean a bigger program than one.

### 3. Qualify the company from its website
Tools: Firecrawl, Claude, Attio
Flow:
- Website read | Scrape the home, about and product pages and ask a cheap model for a yes or no ICP verdict with one reason | with: Firecrawl, Claude | chips: ICP yes or no, reason, what they sell, who buys
= Exclusions | Customers, open deals, active sequences, competitors and recruiters removed before any paid lookup | with: Attio | tag: core: exclusions

- The title proves the need, the website proves the fit. Scrape the home, about and product pages and have a cheap model give a yes or no ICP verdict with one reason. Record what it sells and who buys; step 6 uses both.
- Drop the no's and anything the model could not read.
- Apply core: exclusions. Recruiters surface often in title searches because they list client roles.

### 4. Build the persona lanes
Tools: Claude, Apollo, LinkedIn
Flow:
- The title holder | The person whose seat proved the need is lane one; they run the program your offer feeds | with: Claude | chips: lane 1, runs the program
- Above and beside | The people who fund the program and the peers who share its goal, four to eight lanes in total | with: Claude, Apollo, LinkedIn | chips: CMO, VP Sales, growth, BD, events, CEO under 200
= One angle per lane | Each angle written from what the title proves, in the words that lane uses for the problem | with: Claude | chips: lane, title list, angle, proof

- Lane one is always the title holder. They run the program the title proves, so the angle speaks to it directly: "you run CME courses, need more physicians in them?"
- The other lanes are the people above and beside that seat. For a medical-education title: the CMO, the VP Sales, the director of professional education, field marketing or events, growth, business development, and the CEO under 200 people. Four to eight lanes; stop when a lane would carry the same angle as another.
- Give each lane its own title list with 20 to 30 variations and one angle written from what the tell-tale title proves. Events gets "warm up attendees before your next show".

### 5. Enrich and verify per lane
Tools: Apollo, LeadMagic, Prospeo, MillionVerifier, BounceBan
Flow:
- People per lane | Pull the lane's titles at the qualified companies only, one to three people per lane per company | with: Apollo | chips: lane, company, title, LinkedIn URL
- Email waterfall | Each vendor only sees what the one before it missed | with: LeadMagic, Prospeo | tag: core: enrichment
- Two-pass verification | Valid to the lane's campaign, catch-all to its own | with: MillionVerifier, BounceBan | tag: core: verification

- Pull the people lane by lane, only at companies that survived step 3, one to three per lane per company, using the decision maker rule by size from core.
- Apply core: enrichment.
- Apply core: verification. Keep the lane on every row; campaigns and the weekly read are split by it.

### 6. Write and launch one campaign per lane
Tools: Claude, EmailBison, Instantly (option), HeyReach
Flow:
- Open on the proof | First line names the program the title proves and the result it is missing; one offer, value CTA | with: Claude | chips: {PROGRAM}, {AUDIENCE}, {COMPANY}
= Launch per lane | One campaign per lane from its own inbox set, LinkedIn connection for lanes one and two | with: EmailBison, Instantly, HeyReach | tag: send

- Apply core: copy and send rules.
- Open on the proof the title gives you: "your clinical education team runs courses for surgeons" is a fact, not a compliment. One offer per lane, a value CTA, and the title itself is the personalization. Never say you looked at their org chart.
- Draft three angle variants for email 1 and one threaded nudge for email 2 per lane. Show them to the user before upload.
- Upload leads per lane with `{PROGRAM}`, `{AUDIENCE}`, `{COMPANY}`, scheduled for the next business day. LinkedIn connection on day 1 for lanes one and two.

### 7. Read by lane and feed the next segment
Tools: Attio, Slack, Google Sheets
Flow:
= Weekly read by lane | Companies found, ICP-fit rate, sent, reply rate, interested, meetings per lane; the lanes that reply become the next targeting | with: Attio, Slack, Google Sheets | chips: lane, interested rate, matched title logged as signal

- Weekly: companies found, ICP-fit rate, sent, reply rate, interested rate and meetings, split by lane. A lane under half the best lane's interested rate after two full sends is paused.
- The lanes that reply become the targeting for the next segment: keep them, pick the next tell-tale title in step 1, run again. Log the matched title on the CRM company record as a dated signal of type `employs-title` so later plays can stack it.
- Apply core: credits and handoff.

## Guardrails

- A title that can exist without the need is not a tell-tale title. "Marketing Manager" proves nothing; "Director of Clinical Education" proves a program.
- Companies first, people second. Pulling people before the website check spends credits on companies that fail the ICP.
- Never mention the title search, the org chart or the person whose seat proved the need. The copy speaks to the program.
- One lane per person; someone who fits two goes into the more senior one. Do not run this play and a cold industry play on the same domain in the same month.
- Recruiters and staffing firms are the most common false positive in a title search; remove them before enrichment.

## Example run

User: "/pipeline-org-chart-qualifier for our outbound agency, offer is physician outreach for companies that run accredited education, ICP is US manufacturers 51 to 2000 people that sell to clinicians"

1. Named three tell-tale titles (Medical Education, Clinical Education, CME), expanded to 74 variations.
2. Apollo returned 2,140 people at 486 companies; Ocean.io added 63 domains after dedupe. LinkedIn spot check on 30 companies confirmed 27 real seats.
3. Website read gave 312 ICP yes out of 549; 19 removed under exclusions, mostly recruiters. 293 companies qualified.
4. Eight lanes: clinical education, marketing, sales, growth, business development, product marketing, events, CEO under 200 people.
5. 1,960 people pulled, 1,410 verified valid, 96 catch-all in their own campaigns, 454 flagged with no email and kept.
6. Eight campaigns created, copy approved, scheduled for Monday from separate inbox sets.
7. Week one: clinical education lane 4.1% interested, events 2.8%, product marketing 0.6% and paused. Matched title logged on 293 company records.
