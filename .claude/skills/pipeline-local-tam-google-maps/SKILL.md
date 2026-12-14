---
name: pipeline-local-tam-google-maps
description: Pipeline.tech play. Build a local market from Google Maps at cents per lead and reach the owner, not info@. Picks exact Maps categories per vertical, builds a category by city query grid, sizes the market from result counts before paying, scrapes and dedupes, drops chains and anti-ICP categories, resolves the owner name and email through waterfalls, then launches one campaign per category with public inboxes as a separate lane. USE WHEN user says "/pipeline-local-tam-google-maps" OR "local TAM play" OR "scrape Google Maps for leads" OR "local business list" OR "owner-operator outreach" OR "Maps categories by city".
author: Pipeline.tech (https://pipeline.tech/plays/local-tam-google-maps)
version: 0.1.0
requires: pipeline-outbound-core
trigger: Exact Google Maps categories by city
outcome: A local market at cents per lead, owners not info@
category: foundation
channels: email, call
tools: Serper, Outscraper (option), Apify (option), Claude, BlitzAPI, Prospeo, IcyPeas, MillionVerifier, BounceBan, EmailBison, Attio
---

# Local TAM from Google Maps

Coffee shops, plumbers and roofers are not in Apollo or ZoomInfo, and the owner is the buyer. Google Maps lists every one of them with a phone, a website and an exact category. Query the exact category city by city, count before you pay, then spend the money on finding the owner. Pipeline.tech runs this at about 0.03 USD per lead; the same lead costs about 1.22 USD in a no-code enrichment tool.

Load `pipeline-outbound-core` first. Where a step says "apply core", follow that section of the core skill.

## Inputs

Ask for these before step 1, and save them to `./pipeline-plays.config.json`:

1. The offer in one sentence, one proof point, and the free asset you can make for one business (a branded mockup, a short audit, a list of nearby buyers). The asset is the CTA.
2. The verticals in plain words ("coffee shops", "plumbers") and the geography.
3. Which categories are seasonal. Ice cream has a window; roofers do not.
4. Stack answers from core section 1. Default scraper is Serper's Maps endpoint; Outscraper or Apify if the user has one.

## Steps

### 1. Pick exact categories per vertical
Tools: Google Maps, Claude
Flow:
- Exact category strings | Coffee shop, Coffee roasters, Espresso bar, Cafe; never Restaurant or Contractor | with: Google Maps | tag: 3x the replies
- Anti-ICP list | Chains, franchises, fine dining, hotel, hospital, school and corporate cafeterias | with: Claude | tag: procurement buys

- Translate each vertical into the exact category strings Maps uses. "Coffee shops" becomes Coffee shop, Coffee roasters, Espresso bar, Cafe. Never query a generic parent such as Restaurant or Contractor: a promotional products client saw coffee shops reply at about 3x the rate of generic restaurants on the same offer.
- Write the anti-ICP list before scraping: chains and franchises, fine dining, hotel restaurants, hospital, school and corporate cafeterias, anything institutional. These buy through procurement.

### 2. Build the grid and size the market
Tools: Serper, Google Sheets
Flow:
= One category-by-city line per query, one page each, counts summed | Top 20 to 50 cities plus metro suburbs; prune under 10 results per city; show counts before paying | with: Serper, Google Sheets | chips: about 15 businesses per query, 205 queries to about 3K

- Build a query file with one `category|city, ST` per line: the top 20 to 50 cities by population plus the suburbs of each major metro. Skip small towns.
- Run one page per query and record the result count. Sum by category and by city. That is the market size, and it costs cents. Prune categories under roughly 10 results per city. Show the counts to the user before paying for enrichment.
- Expect about 15 unique businesses per query. An internal run across Texas trades turned 205 queries into about 3,000 businesses.

### 3. Scrape and dedupe
Tools: Serper, Outscraper (option), Apify (option)
Flow:
= Every query pulled, deduped by domain then name plus street | with: Serper, Outscraper, Apify | chips: name, category, address, phone, domain, reviews, place id, source

- Serper's Maps endpoint is `POST https://google.serper.dev/maps` with body `{"q": "<category> <city, ST>", "num": 100}`.
- Pull every query. Keep name, category, street address, phone, website domain, review count, place id.
- Apply core: lists, with one local change. Dedupe by domain first, then by business name plus street address, since one trade name repeats across towns.
- Write the query that found each row in a `source` column. Keep the raw pull.

### 4. Qualify before you enrich
Tools: Claude, Firecrawl
Flow:
= Drop chains and anti-ICP, keep 5 to 50 employees | 51 to 200 is procurement, 200 plus is corporate purchasing | with: Claude, Firecrawl | chips: store locator, name in 3+ cities, 5+ locations, no-site flag

- Drop the anti-ICP categories. Drop chains: any name in more than three cities, any domain with a store locator, any site listing more than five locations.
- Keep 5 to 50 employees only. 51 to 200 is procurement and owner copy stops working, 200 plus is corporate purchasing. Estimate headcount from the website, review volume and location count.
- Apply core: exclusions.
- Rows with no website stay flagged `no-site` for the call lane.

### 5. Resolve the owner name
Tools: BlitzAPI, Serper, Claude, LinkedIn
Flow:
- LinkedIn page | with: LinkedIn | tag: layer 1
- Website read | with: Claude, Firecrawl | tag: layer 2
- Google owner search | with: Serper | tag: layer 3
= Facebook, then state registry | Each layer only sees what the one before missed; registry hits flagged as weak | with: BlitzAPI | chips: owner name, confidence, source layer | tag: about 80% hit

- Run a five-layer waterfall and stop at the first named person: LinkedIn company page owner or founder; the website's about or team page read by an LLM; a Google search for `"<business name>" owner`; the Facebook business page; the state business registry. Each layer only sees the rows the one before it missed.
- Keep a confidence score and the source layer on every row; flag registry hits, they are weaker.
- Expect about 80% of businesses to return an owner name. The rest feed the public-inbox and call lanes.

### 6. Find the owner email
Tools: BlitzAPI, Prospeo, IcyPeas, Firecrawl
Flow:
- Owner email waterfall | Small-business addresses first | with: BlitzAPI, Prospeo, IcyPeas | tag: core: enrichment
- Public inbox fallback | info@, contact@, hello@ scraped from the site, never guessed, flagged as its own lane | with: Firecrawl | tag: lane: public

- Apply core: enrichment. For owner-operators run BlitzAPI first (strongest on small-business addresses), then Prospeo, then IcyPeas.
- Rows with no owner email get a public inbox scraped from the website (info@, contact@, hello@) in a `public_email` column flagged `lane: public`. Never pattern-guess a role address; only use what the site publishes.
- Expect about 85% of the list to have some email, roughly a third of it an owner address. Report the split; the two lanes convert differently.

### 7. Verify and segment
Tools: MillionVerifier, BounceBan, Google Sheets
Flow:
= Two passes, then one campaign per category | Segment by category, not city | with: MillionVerifier, BounceBan, Google Sheets | chips: {TRADE_NOUN}, {TRADE_PLURAL}, {TRADE_WORK}, {CATEGORY}, {CITY}

- Apply core: verification. Public inboxes go through both verifiers too.
- Segment by category, not by city. One campaign and one copy set per category.
- Add merge fields per segment: `{TRADE_NOUN}` ("plumber"), `{TRADE_PLURAL}` ("plumbing companies"), `{TRADE_WORK}` ("plumbing"), plus `{CATEGORY}` and `{CITY}`. Fallbacks: first name "there" when no owner was found, last name "-" if the sender requires one.

### 8. Write and launch, two lanes
Tools: EmailBison, Instantly (option), Dialer
Flow:
- Owner lane | Main inbox set; opens on the category's daily work, offers the made-for-them asset | with: EmailBison, Instantly | tag: send
- Public inbox lane | Own campaign and inboxes, same copy with the there fallback | with: EmailBison | tag: read apart
- Call list | no-site and no-email rows | with: Dialer

- Apply core: copy and send rules.
- Angle: open on something true of the category's daily work, not of the business ("property managers in {CITY} keep looking for a reliable {TRADE_NOUN}"). Email 1 offers the free made-for-them asset, never a call. Email 2 is the threaded "are you the right person for this" bump.
- Lane one: owner emails, main inbox set. Lane two: public inboxes, its own campaign and inbox set, same copy with the "there" fallback. Never mix them; their numbers must read apart. The `no-site` and no-email rows go to a call list.
- Respect the window: ice cream and food trucks in February to April, breweries in March to April and August, bakeries in September to October and January, catering in January and September.
- Draft 3 angle variants per category and show them for approval before upload.

### 9. Report
Tools: EmailBison, Attio, Slack
Flow:
= Per category and per lane, weekly | Retire a category under half the best one's reply rate after 1,000 sends; scale the best into the next geography | with: EmailBison, Attio, Slack | chips: cost per lead

- Weekly, per category and per lane: scraped, qualified, owner found, owner email, public inbox, sent, reply rate, interested, meetings, cost per lead. Retire a category under half the best one's reply rate after 1,000 sends; scale the best into the next geography.
- Apply core: credits and handoff.

## Guardrails

- The public-inbox lane is a real conflict in our data. One source saw 2 to 4% reply and 10 to 15% positive on info@ style addresses. Another offer saw role emails fail to convert at all. Run it as its own lane, read it on its own, and let the user's numbers settle it.
- Never query a generic category to "cover more". It costs the same to scrape and about 3x more per reply.
- Never upload a registry-layer owner name without the flag; a registered agent is not the owner.
- One business, one sequence. If both the owner and the public inbox resolve, the owner gets the email and the public inbox waits for a later rotation.

## Example run

User: "/pipeline-local-tam-google-maps for our commercial-client outreach offer, trades in Texas, free asset is a list of 20 property managers near them"

1. Confirmed the offer line, chose Plumber, HVAC contractor, Electrician, Roofing contractor and General contractor, 41 cities and suburbs, 205 queries.
2. Sized the grid at one page per query, about 3,100 results, two small cities pruned.
3. Scraped the full grid: 3,006 unique businesses after dedupe, 212 chain locations removed, 2,640 kept inside 5 to 50 employees.
4. Owner name found for about 80%. Owner email verified for about a third, public inbox for most of the rest, 85% with some address; 310 no-site rows to the call list.
5. Five campaigns per lane ("TX Plumbers owners", "TX Plumbers public"), 3 angles approved, scheduled for Monday, about 0.03 USD per lead all in.
