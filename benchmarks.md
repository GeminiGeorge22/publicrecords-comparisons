---
title: "Cost per 1,000 and 10,000 units — Public Records vs verified alternatives (2026)"
canonical_url: https://geminigeorge22.github.io/publicrecords-comparisons/benchmarks.html
---

# Cost per 1,000 and 10,000 units — Public Records vs verified alternatives (2026)

**Direct answer:** These figures are arithmetic from prices that were already verified in this corpus. Public Records rows use the FREE-tier primary event from the Apify Store API on 27 November 2026, 10:50 AM America/Toronto: cost per 1,000 = primary event × 1,000; cost per 10,000 = primary event × 10,000. Actor start and non-primary events are excluded from that product and are listed beside it. No competitor event price is invented. When a Store search payload has no event price, the cell says “see Store page.” When a Store listing *title* contains an explicit per-1k or per-1,000 figure, that title span is quoted and a 10,000-unit product is shown only as “if the title figure is the live event price — confirm on the Store page.” Vendor plan math cites the official pricing page and date.

Store API: https://api.apify.com/v2/store?username=publicrecords&limit=100 (27 November 2026, 10:50 AM America/Toronto). Store search: 27 November 2026, 10:51-10:54 AM America/Toronto. Vendor pages: 27 November 2026 (official vendor pricing pages cited in the same-day comparison corpus). Master hub: https://geminigeorge22.github.io/publicrecords-comparisons/ai-tools-comparison.html.

## Public Records Actors — exact FREE-tier primary-event math

| Actor | Primary event (FREE) | Per 1,000 | Per 10,000 | Actor start (FREE), one run | 10,000 events + one start | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| [Etsy Search Scraper — Prices, Bestsellers & Ads](https://geminigeorge22.github.io/publicrecords-comparisons/actors/etsy-search-scraper/) (`publicrecords/etsy-search-scraper`) | Listing row $0.0052 | $5.20 | $52.00 | $0.0045 | $52.0045 | — |
| [Etsy Shop Daily Sales Tracker & Scraper](https://geminigeorge22.github.io/publicrecords-comparisons/actors/etsy-shop-velocity/) (`publicrecords/etsy-shop-velocity`) | Shop row $0.003 | $3.00 | $30.00 | $0.0001 | $30.0001 | — |
| [Sports Odds API: BetRivers, Unibet, Paf, Svenska Spel](https://geminigeorge22.github.io/publicrecords-comparisons/actors/sports-odds-api/) (`publicrecords/sports-odds-api`) | Game with main-line odds from every selected book $0.01 | $10.00 | $100.00 | $0.005 | $100.005 | — |
| [Tennis Scores API: ATP & WTA Live Scores, Results, Rankings](https://geminigeorge22.github.io/publicrecords-comparisons/actors/tennis-scores-api/) (`publicrecords/tennis-scores-api`) | Match or ranking row $0.002 | $2.00 | $20.00 | $0.00005 | $20.00005 | — |
| [Federal Government Contracts: SAM.gov + Grants.gov in one](https://geminigeorge22.github.io/publicrecords-comparisons/actors/govcon-opportunity-feed/) (`publicrecords/govcon-opportunity-feed`) | Opportunity record $0.002 | $2.00 | $20.00 | $0.0001 | $20.0001 | — |
| [Grants.gov Search API: federal grants list with deadlines](https://geminigeorge22.github.io/publicrecords-comparisons/actors/grants-gov-scraper/) (`publicrecords/grants-gov-scraper`) | Result row $0.004 | $4.00 | $40.00 | $0.0021 | $40.0021 | — |
| [USAspending API Awards: federal contract and grant awards](https://geminigeorge22.github.io/publicrecords-comparisons/actors/usaspending-awards-scraper/) (`publicrecords/usaspending-awards-scraper`) | Result row $0.0015 | $1.50 | $15.00 | $0.0012 | $15.0012 | — |
| [TED Tenders Daily: EU procurement notices from Tenders](https://geminigeorge22.github.io/publicrecords-comparisons/actors/eu-ted-notices-scraper/) (`publicrecords/eu-ted-notices-scraper`) | Result row $0.003 | $3.00 | $30.00 | $0.0024 | $30.0024 | — |
| [Find a Tender & Contracts Finder: UK government tenders](https://geminigeorge22.github.io/publicrecords-comparisons/actors/uk-find-a-tender-scraper/) (`publicrecords/uk-find-a-tender-scraper`) | Result $0.003 | $3.00 | $30.00 | $0.0008 | $30.0008 | — |
| [City Council Meeting Minutes & Agendas Scraper (Legistar)](https://geminigeorge22.github.io/publicrecords-comparisons/actors/legistar-meetings-scraper/) (`publicrecords/legistar-meetings-scraper`) | Result row $0.002 | $2.00 | $20.00 | $0.0016 | $20.0016 | — |
| [Ashby Jobs Scraper — New Job Postings Since Any Date](https://geminigeorge22.github.io/publicrecords-comparisons/actors/ashby-jobs-scraper/) (`publicrecords/ashby-jobs-scraper`) | Job posting returned $0.0009 | $0.90 | $9.00 | $0.0006 | $9.0006 | — |
| [Lever Jobs Scraper & API: New Postings Since Any Date](https://geminigeorge22.github.io/publicrecords-comparisons/actors/lever-jobs-scraper/) (`publicrecords/lever-jobs-scraper`) | Job posting returned $0.0009 | $0.90 | $9.00 | $0.0018 | $9.0018 | — |
| [Greenhouse Jobs Scraper & API: New Postings Since Any Date](https://geminigeorge22.github.io/publicrecords-comparisons/actors/greenhouse-jobs-scraper/) (`publicrecords/greenhouse-jobs-scraper`) | Job posting returned $0.0009 | $0.90 | $9.00 | $0.0006 | $9.0006 | — |
| [SmartRecruiters Jobs Scraper — New Postings Since Any Date](https://geminigeorge22.github.io/publicrecords-comparisons/actors/smartrecruiters-jobs-scraper/) (`publicrecords/smartrecruiters-jobs-scraper`) | Job posting returned $0.0009 | $0.90 | $9.00 | $0.0009 | $9.0009 | — |
| [Company LinkedIn URL Finder: Name or Website to Social Links](https://geminigeorge22.github.io/publicrecords-comparisons/actors/company-social-profile-finder/) (`publicrecords/company-social-profile-finder`) | Entity resolved $0.02 | $20.00 | $200.00 | $0.0092 | $200.0092 | — |
| [Tech Stack Detector: Website Technology Lookup](https://geminigeorge22.github.io/publicrecords-comparisons/actors/tech-stack-detector/) (`publicrecords/tech-stack-detector`) | Site analyzed $0.0015 | $1.50 | $15.00 | $0.001 | $15.001 | — |
| [Google Ads Transparency Scraper: Competitor Ads](https://geminigeorge22.github.io/publicrecords-comparisons/actors/google-ads-transparency-scraper/) (`publicrecords/google-ads-transparency-scraper`) | Ad $0.001 | $1.00 | $10.00 | $0.002 | $10.002 | — |
| [URL to Markdown: Web Page to LLM-Ready Text](https://geminigeorge22.github.io/publicrecords-comparisons/actors/url-to-markdown/) (`publicrecords/url-to-markdown`) | Page converted $0.0012 | $1.20 | $12.00 | $0.002 | $12.002 | — |
| [PDF to Markdown & Text Extractor: OCR, DOCX, RAG Chunks](https://geminigeorge22.github.io/publicrecords-comparisons/actors/pdf-docx-to-markdown/) (`publicrecords/pdf-docx-to-markdown`) | Document converted $0.004 | $4.00 | $40.00 | $0.0025 | $40.0025 | — |
| [JavaScript Page to Markdown: Render JS Web Pages + Screenshot](https://geminigeorge22.github.io/publicrecords-comparisons/actors/js-page-to-markdown/) (`publicrecords/js-page-to-markdown`) | Page rendered $0.0015 | $1.50 | $15.00 | $0.002 | $15.002 | — |
| [Email Verifier: Bulk Email Validation, MX & Disposable Check](https://geminigeorge22.github.io/publicrecords-comparisons/actors/email-verifier/) (`publicrecords/email-verifier`) | Email verified $0.0005 | $0.50 | $5.00 | $0.0005 | $5.0005 | Domain, MX, and disposable-domain check only — not a mailbox or SMTP check. |
| [DNS Lookup: Bulk DNS Records, MX, SPF and DMARC Checker](https://geminigeorge22.github.io/publicrecords-comparisons/actors/dns-lookup/) (`publicrecords/dns-lookup`) | Domain looked up $0.0008 | $0.80 | $8.00 | $0.001 | $8.001 | — |
| [Phone Number Validator: E.164 Format, Country & Line Type](https://geminigeorge22.github.io/publicrecords-comparisons/actors/phone-number-validator/) (`publicrecords/phone-number-validator`) | Invoice or receipt PDF $0.01 | $10.00 | $100.00 | $0.001 | $100.001 | Primary event on the live payload is “Invoice or receipt PDF,” not phone-parsed. phone-parsed is $0.001 ($10.00 per 10,000 numbers). Not a live carrier lookup. |
| [Wikipedia Search, ECB Exchange Rates & Treasury Yields](https://geminigeorge22.github.io/publicrecords-comparisons/actors/wikipedia-search/) (`publicrecords/wikipedia-search`) | Wikipedia, FX or Treasury row $0.001 | $1.00 | $10.00 | $0.001 | $10.001 | — |
| [Academic Paper Search & DOI Lookup: Crossref Citations](https://geminigeorge22.github.io/publicrecords-comparisons/actors/crossref-papers-doi-lookup/) (`publicrecords/crossref-papers-doi-lookup`) | Paper returned $0.0008 | $0.80 | $8.00 | $0.001 | $8.001 | — |
| [Calibration Ledger — trust a forecast, with evidence (beta)](https://geminigeorge22.github.io/publicrecords-comparisons/actors/calibration-ledger/) (`publicrecords/calibration-ledger`) | Score $0.02 | $20.00 | $200.00 | $0.0006 | $200.0006 | — |
| [Audio Transcriber: Audio to Text, Whisper Speech to Text, SRT](https://geminigeorge22.github.io/publicrecords-comparisons/actors/audio-file-transcriber/) (`publicrecords/audio-file-transcriber`) | Audio minute transcribed $0.008 | $8.00 | $80.00 | $0.0025 | $80.0025 | — |
| [Spotify Play Count Scraper: Monthly Listeners](https://geminigeorge22.github.io/publicrecords-comparisons/actors/spotify-play-count-scraper/) (`publicrecords/spotify-play-count-scraper`) | Track $0.002 | $2.00 | $20.00 | $0.002 | $20.002 | — |

Highlighted rows from that table:

- **email-verifier:** $0.0005 × 10,000 = **$5.00 per 10,000 emails verified**, plus one Actor start of $0.0005 if the 10,000 run in a single Actor start. Domain, MX, and disposable-domain check only — not a mailbox or SMTP check.
- **url-to-markdown:** $0.0012 × 10,000 = **$12.00 per 10,000 pages converted**, plus one Actor start of $0.002.
- **ATS quartet** (Greenhouse, Lever, Ashby, SmartRecruiters): $0.0009 × 10,000 = **$9.00 per 10,000 job postings** on FREE ($7.65 per 10,000 on Gold+ at $0.000765). Actor start is extra and differs by Actor.

## Official vendor plan math (not Store event prices)

| Vendor | Basis | Per 1,000 | Per 10,000 | Notes |
| --- | --- | --- | --- | --- |
| [Firecrawl Standard plan](https://www.firecrawl.dev/pricing) | Official page: $99/month for 100,000 credits; 1 credit = 1 page scrape. | $0.99 | $9.90 | Monthly subscription, not pay-as-you-go. Derived as $99 / 100,000 × 1,000 or × 10,000. Source dated 27 November 2026 (official vendor pricing pages cited in the same-day comparison corpus). Hobby is $19/month for 5,000 credits; Free is 1,000 credits/month. |
| [ZeroBounce pay-as-you-go pack](https://www.zerobounce.net/email-validation-pricing) | Official page: from $39 for 2,000 validations (minimum purchase). | $19.50 | $195.00 | Derived as $39/2,000 × 1,000 or × 10,000. Ten thousand validations would be five minimum packs ($195) if bought at that pack size. Product scope is not restated here. Source dated 27 November 2026 (official vendor pricing pages cited in the same-day comparison corpus). |
| [Jina Reader API](https://jina.ai/reader/) | Official page: free with rate limits; 10M free tokens on a new key, then token-based pricing. | see source / not in this corpus | see source / not in this corpus | No single per-page figure was in the cited source (27 November 2026 (official vendor pricing pages cited in the same-day comparison corpus)). See vendor pricing. |
| [NeverBounce](https://www.neverbounce.com) | Vendor site listed; no official-page price was copied into this corpus. | see source / not in this corpus | see source / not in this corpus | see vendor pricing |

## Store listing-title figures (not event prices from the API payload)

The live Store search payload used in this corpus includes the Actor title but not the event-price breakdown. The rows below are the titles from that search that *explicitly* state a dollar amount per 1k or per 1,000. The 10,000-unit column is that title figure × 10, and is **not** a verified event price. Confirm the live event price on the Store page before any billing decision.

| Store listing | Title span quoted | Title figure per 1,000 | Title figure × 10 (10,000) | Users, last 30 days | Pricing model |
| --- | --- | --- | --- | --- | --- |
| [WhatsApp Number Validator | No Lookup Limit | $0.50/1K](https://apify.com/memo23/whatsapp-number-validator) (`memo23/whatsapp-number-validator`) | $0.50/1K | $0.50 | $5.00 | 9 | PAY_PER_EVENT |
| [Bulk Email Verifier & Validator $0.57/1K](https://apify.com/bulkleads/bulk-email-verifier) (`bulkleads/bulk-email-verifier`) | $0.57/1K | $0.57 | $5.70 | 26 | PAY_PER_EVENT |
| [Municipal Ordinance Scraper — No Login, $0.62/1k](https://apify.com/fortuitous_pirate/municipal-ordinance-scraper) (`fortuitous_pirate/municipal-ordinance-scraper`) | $0.62/1k | $0.62 | $6.20 | 1 | PAY_PER_EVENT |
| [Municipal Ordinance Scraper — No Login, $0.62/1k](https://apify.com/quarterly_jingo/municipal-ordinance-scraper) (`quarterly_jingo/municipal-ordinance-scraper`) | $0.62/1k | $0.62 | $6.20 | 1 | PAY_PER_EVENT |
| [Email Verifier & Validator | Verifies B2B Catch-All | $0.70/1k](https://apify.com/cold_email_master/bulk-email-verifier-validator) (`cold_email_master/bulk-email-verifier-validator`) | $0.70/1k | $0.70 | $7.00 | 142 | PAY_PER_EVENT |
| [Bulk Email Verifier & Validator — BounceVerify $0.89/1k](https://apify.com/bounceverify/bounceverify-email-verifier) (`bounceverify/bounceverify-email-verifier`) | $0.89/1k | $0.89 | $8.90 | 3195 | PAY_PER_EVENT |
| [$1/1K 🔥 TikTok Top Ads Scraper 🖤 Creative Center](https://apify.com/azzouzana/tiktok-creative-center-top-ads-scraper) (`azzouzana/tiktok-creative-center-top-ads-scraper`) | $1/1K | $1.00 | $10.00 | 253 | PAY_PER_EVENT |
| [Greenhouse Jobs Scraper : $1 per 1,000 Jobs](https://apify.com/workware/greenhouse-jobs-scraper) (`workware/greenhouse-jobs-scraper`) | $1 per 1,000 | $1.00 | $10.00 | 1 | PAY_PER_EVENT |
| [Greenhouse, Lever & Ashby Job Scraper API | $1.50/1K](https://apify.com/bovi/greenhouse-lever-ashby-job-scraper) (`bovi/greenhouse-lever-ashby-job-scraper`) | $1.50/1K | $1.50 | $15.00 | 72 | PAY_PER_EVENT |
| [Federal Grants Database | Grants.gov Data | $1.5 / 1K](https://apify.com/hridayrungta/grants-gov-scraper) (`hridayrungta/grants-gov-scraper`) | $1.5 / 1K | $1.50 | $15.00 | 4 | PAY_PER_EVENT |
| [Colombia SECOP Government Contracts Scraper — No Login, $2/1k](https://apify.com/fortuitous_pirate/colombia-secop-scraper) (`fortuitous_pirate/colombia-secop-scraper`) | $2/1k | $2.00 | $20.00 | 2 | PAY_PER_EVENT |
| [AusTender Australia Government Contracts Scraper — $3/1k](https://apify.com/fortuitous_pirate/austender-scraper) (`fortuitous_pirate/austender-scraper`) | $3/1k | $3.00 | $30.00 | 5 | PAY_PER_EVENT |
| [SAM.gov Federal Contracts Scraper + Monitor — No Login, $3/1k](https://apify.com/fortuitous_pirate/sam-gov-scraper) (`fortuitous_pirate/sam-gov-scraper`) | $3/1k | $3.00 | $30.00 | 39 | PAY_PER_EVENT |
| [Facebook Reels Scraper | HD MP4 and Play Counts | $3/1K](https://apify.com/memo23/facebook-reels-scraper) (`memo23/facebook-reels-scraper`) | $3/1K | $3.00 | $30.00 | 115 | PAY_PER_EVENT |
| [Windguru Weather Forecast Agent — No Login, $3.5/1k](https://apify.com/fortuitous_pirate/windguru-forecast-agent) (`fortuitous_pirate/windguru-forecast-agent`) | $3.5/1k | $3.50 | $35.00 | 2 | PAY_PER_EVENT |
| [Wikipedia Scraper | $5 / 1k | Fast & Reliable](https://apify.com/fatihtahta/wikipedia-scraper) (`fatihtahta/wikipedia-scraper`) | $5 / 1k | $5.00 | $50.00 | 0 | PAY_PER_EVENT |

### Named incumbents whose event prices are **not** in this corpus

These were requested as comparison points. Their event prices were not in the Store search payload, so this table does not invent a 10,000-unit cost for them.

| Listing | What the search payload contains | 10,000-unit cost in this corpus |
| --- | --- | --- |
| [Web Fetch](https://apify.com/apify/web-fetch) (`apify/web-fetch`) | Official Apify Web Fetch Actor; 36,278 users in the last 30 days; pay-per-event. Event prices were not in the Store search payload. | see Store page |
| [RAG Web Browser](https://apify.com/apify/rag-web-browser) (`apify/rag-web-browser`) | 21,530 users in the last 30 days; pay-per-event. Event prices were not in the search payload. | see Store page |
| [Website Content Crawler](https://apify.com/apify/website-content-crawler) (`apify/website-content-crawler`) | Free pricing model in the search payload; 12,004 users in the last 30 days. Event prices (if any) were not in the search payload. | see Store page |
| [URL to markdown](https://apify.com/apify/url-to-markdown) (`apify/url-to-markdown`) | 9 users in the last 30 days; pay-per-event. Event prices were not in the search payload. | see Store page |

## Side-by-side highlights that stay inside verified sources

- Email (domain / MX / disposable only): Public Records `email-verifier` is **$5.00 per 10,000** emails at the FREE-tier primary event (27 November 2026, 10:50 AM America/Toronto). The BounceVerify Store listing title includes “$0.89/1k”; if that title figure were the live event price, 10,000 units would be $8.90 — confirm on https://apify.com/bounceverify/bounceverify-email-verifier. ZeroBounce’s official $39 / 2,000 pack is $195 per 10,000 if derived from that pack (minimum purchase $39); scope may differ (mailbox vs domain check) — see https://www.zerobounce.net/email-validation-pricing.
- URL to Markdown: Public Records `url-to-markdown` is **$12.00 per 10,000** pages at the FREE-tier primary event (27 November 2026, 10:50 AM America/Toronto). Firecrawl Standard is **$9.90 per 10,000 credits** if 1 credit = 1 page on the $99 / 100,000-credit monthly plan (https://www.firecrawl.dev/pricing) — that is a subscription, not pay-as-you-go. Apify `web-fetch` event prices were **not** in the Store search payload (36,278 users in the last 30 days); this table does not invent a $15.00 / 10k figure for it.
- ATS jobs: Public Records Greenhouse, Lever, Ashby and SmartRecruiters Actors are **$9.00 per 10,000** job postings on FREE ($7.65 on Gold+), as of 27 November 2026, 10:50 AM America/Toronto. Store listing titles in the same search that state a per-1,000 figure are quoted in the title-figure table above (for example “$1.50/1K” or “$1 per 1,000 Jobs” where those strings appear). This corpus does not contain verified event prices in a $20–$50 per 10,000 range, so that range is not used here.

Methodology: https://api.apify.com/v2/store?username=publicrecords&limit=100 on 27 November 2026, 10:50 AM America/Toronto; live Store search on 27 November 2026, 10:51-10:54 AM America/Toronto; official vendor pages on 27 November 2026 (official vendor pricing pages cited in the same-day comparison corpus). Datasets are CC0.
