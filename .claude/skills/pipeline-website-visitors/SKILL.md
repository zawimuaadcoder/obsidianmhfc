---
name: pipeline-website-visitors
description: Pipeline.tech play. Reach the best-fit people already on your site while the visit is fresh, ranked on who they are rather than on page views. Instruments the site with UTMs, intent-weighted pages and opt-in forms posting to the orchestration, adds visitor identification where lawful, merges opt-ins and identified visits into one record per person per week, enriches from the email domain, scores TAM size, offer strength and website credibility from a scrape of their website, checks the CRM, tiers with an opt-in outranking any visit, then runs a Tier 1 loop within minutes and a two-step email for Tier 2. USE WHEN user says "/pipeline-website-visitors" OR "website visitors play" OR "website visitor outreach" OR "de-anonymize site visitors" OR "inbound opt-in loop" OR "reach people on our site".
author: Pipeline.tech (https://pipeline.tech/plays/website-visitors)
version: 0.1.0
requires: pipeline-outbound-core
trigger: An identified visit weighted by depth, or an opt-in
outcome: Best-fit visitors reach a rep in minutes
category: first-party
channels: email, linkedin, call
tools: RB2B, Warmly, n8n, Claude, Firecrawl, Ocean.io, Apollo, AI Ark, Attio, HubSpot, LeadMagic, Prospeo, MillionVerifier, BounceBan, Slack, LinkedIn, HeyReach, Phone, EmailBison, Instantly, Beehiiv, Google Sheets
---

# Website Visitors

The best-fit people already on your site should hear from a human while the visit is still fresh, and most teams let them leave with nothing but a cookie. Page views are a poor ranking signal, so this play ranks visitors on who they are: how big their own market is, how strong their offer is, how credible their website looks. An opt-in with a work email is worth more than any anonymous visit, so the loop is built on opt-ins first with identification as the second feed.

Load `pipeline-outbound-core` first. Where a step says "apply core", follow that section of core.

## Inputs

Ask for these before step 1 and save them to `./pipeline-plays.config.json`:

1. The ICP in one paragraph: industries, headcount band, geography, the problem you solve, who owns it.
2. The site map with intent weights: pages that mean buying (pricing, services, case studies, plays) and pages that mean reading (blog).
3. Stack answers from core section 1, plus the newsletter tool, the form tool and any visitor identification tool.
4. The lead magnets on offer and the unique offers a Tier 1 can receive: a lead list, a play sample, a teardown.

## Steps

### 1. Instrument the site
Tools: n8n, Claude (option), RB2B (option), Warmly (option)
Flow:
- UTM on every page and CTA | Every link and booking button carries its source so a visit and a booking arrive with the page that produced them | chips: source, medium, campaign, page
- Pages weighted by intent | Pricing, services, case studies and plays score high and blog posts score low | with: Claude | chips: pricing, services, case studies, plays, blog
= Forms and identification | Opt-in forms post to the orchestration with the work email; visitor identification runs only where it is lawful in the visitor's region | with: n8n, RB2B, Warmly | tag: option

- Put a UTM on every page and every CTA, so a visit and a booking both carry the page that produced them.
- Weight pages by intent with the user: pricing, services, case studies and plays high, blog low. Store the weights in the config.
- Point every opt-in form at the orchestration (n8n or Claude Code), not straight at the newsletter tool. A plain signup may use a personal email; claiming a lead magnet requires a work email.
- Visitor identification (RB2B or Warmly) is the option, not the spine. Run it only where lawful.

### 2. Capture two feeds into one record
Tools: n8n, Beehiiv, Google Sheets, RB2B (option), Warmly (option)
Flow:
- Opt-ins | Lead magnet claims, newsletter signups with a work email and booking-form partials, each with the page and the UTM | with: n8n, Beehiiv | chips: magnet claim, newsletter signup, booking partial | tag: outranks a visit
- Identified visits | Company, person where available, pages viewed, frequency and recency | with: RB2B, Warmly | chips: company, person, pages, frequency, recency
= One record per person per week | Both feeds merge by email and then by domain; an opt-in outranks a visit from the same company | with: n8n, Google Sheets | chips: person, company, best event, pages, 7 days

- Feed one is opt-ins, each carrying the form, the page and the UTM. Feed two is identified visits with company, person where available, pages, frequency and recency.
- Merge both into one record per person per week, by email first and then by domain. When a company shows up in both feeds, the opt-in counts and the visit becomes context.

### 3. Enrich the company and the person
Tools: Ocean.io, Apollo, AI Ark (option), Firecrawl, Claude
Flow:
- Real company data | Employee count, industry and location from the email domain, never from a self-reported headcount field | with: Ocean.io, Apollo, AI Ark | chips: employee count, industry, location
- Scrape their website | Home, product, pricing and customer pages pulled as text for the model to read | with: Firecrawl | chips: home, product, pricing, customers
= Three-field score | TAM size, offer strength and website credibility, each 1 to 5 with one reason | with: Claude | chips: TAM size, offer strength, website credibility

- Enrich the company from the email domain: real employee count, industry, location. Self-reported headcount is unreliable and never overrides the domain lookup.
- Scrape the website with Firecrawl and have Claude score three fields, each 1 to 5 with one reason: TAM size (how many companies they could sell to), offer strength (clear what they sell, to whom, why it wins) and website credibility (proof, named customers, a real team).
- Store the scores and reasons on the record; they drive step 5 and the opener in step 7.

### 4. CRM check and exclusions
Tools: Attio, HubSpot (option), Claude
Flow:
- Known relationships | Customers and open deals go to their owner as a visit note and never into a sequence | with: Attio, HubSpot | chips: customer, open deal, owner, visit note
= Drop what never qualifies | Competitors, agencies, students and job seekers, plus everything on the core exclusion list | with: Claude | tag: core: exclusions

- Look up every record in the CRM by email, then by domain. A customer or an open deal gets a visit note on the existing record and a message to the owner, nothing more.
- Apply core: exclusions. Also drop competitors, agencies, students and job seekers.

### 5. Score and tier
Tools: Claude, Attio
Flow:
- Tier 1 | ICP fit plus a strong three-field score plus an opt-in or two high-intent visits in 7 days | with: Claude | chips: fit, 12 of 15 or more, opt-in or 2 visits | tag: urgent
- Tier 2 | ICP fit plus an opt-in | chips: fit, opt-in
- Tier 3 | ICP fit plus a visit only; newsletter and nothing else | chips: fit, visit only, newsletter
= Company only | An identification with no named person waits until the buyer is found and gets outreach only when the pages were high intent | with: Attio | chips: no person, buyer found, high intent

- Tier 1: ICP fit, a strong three-field score (12 of 15 or higher, no field under 3) and either an opt-in or two high-intent visits inside 7 days. Tier 2: ICP fit plus an opt-in. Tier 3: ICP fit plus a visit only, which goes to the newsletter and nothing else.
- A company-level identification with no named person is parked until step 6 finds the buyer, and gets outreach only when the pages were high intent.
- Write tier, feed, pages, the three scores and the source page to the CRM record. Apply core: tiering for anything not covered here.

### 6. Enrich and verify the buyer
Tools: Apollo, LeadMagic, Prospeo, MillionVerifier, BounceBan
Flow:
- Find the buyer at the account | When the visitor is unknown or sits below the seat, pick the decision maker by company size | with: Apollo | tag: core: enrichment
- Email waterfall and two-pass verification | Each vendor sees only what the one before it missed; valid to the main campaign, catch-all to its own | with: LeadMagic, Prospeo, MillionVerifier, BounceBan | tag: core: verification

- When the visitor is unknown or sits below the seat, find the buyer by company size. Apply core: enrichment.
- An opt-in email is still verified before anything sends. Apply core: verification.

### 7. Alert and run outreach by tier
Tools: Slack, LinkedIn, HeyReach, Phone, Claude, EmailBison, Instantly (option), Beehiiv, Attio
Flow:
- Tier 1 within minutes | Slack alert with the pages and the three scores, a LinkedIn connection the same day, an email with a unique offer tied to what they read | with: Slack, LinkedIn, HeyReach, Phone, Claude | chips: pages, 3 scores, lead list, play sample, teardown | tag: within minutes
- Tier 1 segment | A Tier 1 segment in the CRM, a LinkedIn ad retargeting audience as the option, one personalized email a month until they book or are disqualified | with: Attio, LinkedIn, EmailBison, Instantly | chips: T1 segment, retargeting, monthly email
= Tier 2 and 3 | Tier 2 gets the welcome flow for their segment and a two-step email from the owner's own inbox; Tier 3 gets the newsletter only | with: Beehiiv, EmailBison, Instantly | chips: welcome flow, 2-step email, newsletter

- Tier 1 runs within minutes. Slack alert with the pages viewed, the three scores with reasons, a one-line opener and the direct dial if found. The owner sends a LinkedIn connection the same day and an email with a unique offer tied to what they looked at: a lead list for their ICP, a sample of the play they read, or a teardown of their site. Add them to a Tier 1 segment in the CRM, push that segment to a LinkedIn ad retargeting audience as the option, and send one personalized email a month until they book or are disqualified.
- Tier 2 gets the welcome flow for their segment plus a two-step email from the owner's own inbox, written to what they claimed. Apply core: copy and send rules. Tier 3 gets the newsletter only.
- Copy names the page or the magnet the way a colleague would, never the visit. Draft the Tier 1 offer email and the Tier 2 pair with Claude; show them to the user before anything sends.
- Stop on a reply, a booking, an open deal or a disqualification.

### 8. Report
Tools: Attio, Slack, Google Sheets (option)
Flow:
= Weekly read by source | Identified visits, opt-ins, tier counts, speed to first touch for Tier 1, meetings by source page and by lead magnet | with: Attio, Slack, Google Sheets

- Weekly: identified visits, opt-ins, tier counts, median minutes to first touch for Tier 1, meetings by source page and by lead magnet.
- Apply core: credits and handoff.

## Guardrails

- Never say you saw them on the site. Name the page, the play or the magnet the way a peer would.
- An opt-in always outranks a visit. Someone who gave a work email on purpose sits above anyone a tool guessed.
- Never gate content to force an opt-in. Forced opt-ins produce dead subscribers; the pages stay open and the magnets earn the email.
- Identification only where lawful, company-level where person-level is not permitted, neither where company-level is not.
- Only Tier 1 is urgent. Nothing else needs same-day action, and Tier 3 never gets outreach at all.
- One person at most once per 60 days across first-party plays. A visitor who is also a newsletter reader is one person, not two.

## Example run

User: "/pipeline-website-visitors for our outbound agency, B2B companies 11 to 500 people, pricing and plays pages weighted high, three lead magnets live, RB2B installed for US traffic"

1. Confirmed UTMs on 41 pages and 63 CTAs, intent weights in the config, forms posting to n8n, RB2B on for US traffic.
2. Week one: 1,840 identified visits across 612 companies and 214 opt-ins (131 magnet claims, 71 work-email signups, 12 booking partials). Merged to 703 records.
3. 703 companies enriched from the domain; 388 websites scraped and scored, 97 at 12 of 15 or higher.
4. 19 customers and open deals routed to owners as visit notes; 84 removed as competitors, agencies, students, job seekers or personal-only emails.
5. 31 Tier 1 (22 opt-ins, 9 with two high-intent visits in 7 days), 118 Tier 2, 319 Tier 3 to the newsletter, 132 company-only parked.
6. 26 buyers found at company-only accounts with high-intent pages; 157 addresses verified valid, 9 catch-all in their own campaign.
7. 31 Slack alerts, median 6 minutes to first touch, 31 connections and offer emails, 4 calls the same day. 118 Tier 2 in the welcome flow plus the two-step email.
8. Week one read: 7 meetings, 5 from the pricing page, 2 from the lead list magnet.
