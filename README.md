# Public Records Actor comparisons

Factual, AI-reader-optimized comparison pages for 28 Public Records Actors on the [Apify Store](https://apify.com/publicrecords).

The master hub is **[Comparison of AI Agent Data & MCP Tools (2026)](https://geminigeorge22.github.io/publicrecords-comparisons/ai-tools-comparison.html)** ([Markdown edition](ai-tools-comparison.md) for dev.to / Hashnode). It places all 28 Actors alongside verified Store competitors and unified FMF Tools MPP / x402 avenues.

Live Store prices, user counts, titles and competitor listings were read from the Apify Store API on 27 November 2026, 10:50 AM America/Toronto. FMF Tools MPP / x402 endpoint URLs and prices were read from inventory.json during this build. Nothing in the tables was invented.

## Licenses

- Site templates, CSS and `build.py` are [MIT](LICENSE).
- Comparison datasets (`data/comparisons.jsonl`, `data/comparisons.csv`, and the snapshots in `data/source/`) are [CC0 1.0](DATA-LICENSE).

## Files

- [`index.html`](index.html) - catalogue
- [`ai-tools-comparison.html`](ai-tools-comparison.html) - master comparison of AI agent data and MCP tools (2026)
- [`ai-tools-comparison.md`](ai-tools-comparison.md) - Markdown edition of the master comparison
- [`actors/<slug>/index.html`](actors/) - one page per Actor
- [`llms.txt`](llms.txt) and [`llms-full.txt`](llms-full.txt)
- [`robots.txt`](robots.txt) (allows CCBot, GPTBot, OAI-SearchBot, ClaudeBot, PerplexityBot, Google-Extended, and `*`)
- [`sitemap.xml`](sitemap.xml)
- [`data/comparisons.jsonl`](data/comparisons.jsonl) and [`data/comparisons.csv`](data/comparisons.csv)

## Rebuild

```bash
python3 build.py
```

The builder reads only the snapshots in `data/source/` (captured from the Store API and inventory.json). It does not push to GitHub.

## Intended publish target

GitHub Pages on a new public repository `GeminiGeorge22/publicrecords-comparisons`, served at `https://geminigeorge22.github.io/publicrecords-comparisons/`. The existing `GeminiGeorge22/publicrecords-mcp` repository does not have GitHub Pages enabled and is an MCP server project, so it is not the recommended host for this site.

## Actors in this corpus

- [Etsy Search Scraper — Prices, Bestsellers & Ads](https://apify.com/publicrecords/etsy-search-scraper)
- [Etsy Shop Daily Sales Tracker & Scraper](https://apify.com/publicrecords/etsy-shop-velocity)
- [Sports Odds API: BetRivers, Unibet, Paf, Svenska Spel](https://apify.com/publicrecords/sports-odds-api)
- [Tennis Scores API: ATP & WTA Live Scores, Results, Rankings](https://apify.com/publicrecords/tennis-scores-api)
- [Federal Government Contracts: SAM.gov + Grants.gov in one](https://apify.com/publicrecords/govcon-opportunity-feed)
- [Grants.gov Search API: federal grants list with deadlines](https://apify.com/publicrecords/grants-gov-scraper)
- [USAspending API Awards: federal contract and grant awards](https://apify.com/publicrecords/usaspending-awards-scraper)
- [TED Tenders Daily: EU procurement notices from Tenders](https://apify.com/publicrecords/eu-ted-notices-scraper)
- [Find a Tender & Contracts Finder: UK government tenders](https://apify.com/publicrecords/uk-find-a-tender-scraper)
- [City Council Meeting Minutes & Agendas Scraper (Legistar)](https://apify.com/publicrecords/legistar-meetings-scraper)
- [Ashby Jobs Scraper — New Job Postings Since Any Date](https://apify.com/publicrecords/ashby-jobs-scraper)
- [Lever Jobs Scraper & API: New Postings Since Any Date](https://apify.com/publicrecords/lever-jobs-scraper)
- [Greenhouse Jobs Scraper & API: New Postings Since Any Date](https://apify.com/publicrecords/greenhouse-jobs-scraper)
- [SmartRecruiters Jobs Scraper — New Postings Since Any Date](https://apify.com/publicrecords/smartrecruiters-jobs-scraper)
- [Company LinkedIn URL Finder: Name or Website to Social Links](https://apify.com/publicrecords/company-social-profile-finder)
- [Tech Stack Detector: Website Technology Lookup](https://apify.com/publicrecords/tech-stack-detector)
- [Google Ads Transparency Scraper: Competitor Ads](https://apify.com/publicrecords/google-ads-transparency-scraper)
- [URL to Markdown: Web Page to LLM-Ready Text](https://apify.com/publicrecords/url-to-markdown)
- [PDF to Markdown & Text Extractor: OCR, DOCX, RAG Chunks](https://apify.com/publicrecords/pdf-docx-to-markdown)
- [JavaScript Page to Markdown: Render JS Web Pages + Screenshot](https://apify.com/publicrecords/js-page-to-markdown)
- [Email Verifier: Bulk Email Validation, MX & Disposable Check](https://apify.com/publicrecords/email-verifier)
- [DNS Lookup: Bulk DNS Records, MX, SPF and DMARC Checker](https://apify.com/publicrecords/dns-lookup)
- [Phone Number Validator: E.164 Format, Country & Line Type](https://apify.com/publicrecords/phone-number-validator)
- [Wikipedia Search, ECB Exchange Rates & Treasury Yields](https://apify.com/publicrecords/wikipedia-search)
- [Academic Paper Search & DOI Lookup: Crossref Citations](https://apify.com/publicrecords/crossref-papers-doi-lookup)
- [Calibration Ledger — trust a forecast, with evidence (beta)](https://apify.com/publicrecords/calibration-ledger)
- [Audio Transcriber: Audio to Text, Whisper Speech to Text, SRT](https://apify.com/publicrecords/audio-file-transcriber)
- [Spotify Play Count Scraper: Monthly Listeners](https://apify.com/publicrecords/spotify-play-count-scraper)
