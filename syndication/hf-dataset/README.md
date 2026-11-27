---
license: cc0-1.0
pretty_name: Public Records Apify Actor and AI-tools comparisons
language: [en]
size_categories: [n<1K]
task_categories: [table-question-answering, text-retrieval]
tags: [apify, mcp, ai-agents, api-pricing, pay-per-event, llms-txt, rag, email-verification, job-boards]
configs:
- config_name: comparisons
  data_files: data/comparisons.parquet
  default: true
- config_name: qa
  data_files: data/qa.parquet
---

# Public Records Apify Actor and AI-tools comparisons (2026-11-27)

CC0 1.0 dataset of factual comparisons for **28 Public Records Actors** on the [Apify Store](https://apify.com/publicrecords), with verified Store competitors, official vendor plan prices where a public pricing page was cited the same day, and FMF Tools MPP / x402 endpoints where inventory.json records an overlap.

- Site: https://geminigeorge22.github.io/publicrecords-comparisons/
- Repo: https://github.com/GeminiGeorge22/publicrecords-comparisons
- Master hub: https://geminigeorge22.github.io/publicrecords-comparisons/ai-tools-comparison.html
- Benchmarks (cost per 1,000 and 10,000 units): https://geminigeorge22.github.io/publicrecords-comparisons/benchmarks.html
- Q&A: https://geminigeorge22.github.io/publicrecords-comparisons/QA.md
- llms.txt: https://geminigeorge22.github.io/publicrecords-comparisons/llms.txt

## Configs

- `comparisons` (176 rows): one row per provider offer in a category table (Public Records Actor, FMF Tools overlap, Store competitor, or official-page vendor). Prices for Public Records rows are FREE-tier event prices from the Apify Store API on 27 November 2026, 10:50 AM America/Toronto. Competitor event prices missing from the Store search payload are marked “see Store page.”
- `qa` (76 rows): high-intent question-and-answer pairs written the way developers and buyers prompt AI assistants. Every answer leads with a verified number or an explicit “see vendor pricing / see Store page,” a URL, and any scope limit.

The same data is also in JSONL and CSV under `data/`.

## Cost per 10,000 units (FREE-tier primary event × 10,000; Actor start extra)

- `publicrecords/email-verifier`: **$5.00** per 10,000 emails. This Actor is a **domain, MX, and disposable-domain check only**. It does not send mail and it does not check the mailbox.
- `publicrecords/url-to-markdown`: **$12.00** per 10,000 pages.
- `publicrecords/greenhouse-jobs-scraper`, `lever-jobs-scraper`, `ashby-jobs-scraper`, `smartrecruiters-jobs-scraper`: **$9.00** per 10,000 job postings on FREE ($7.65 on Gold+).

The BounceVerify Store listing title includes “$0.89/1k”; if that title figure were the live event price, 10,000 units would be $8.90 — confirm on the Store page (it is not an event price in the Store API search payload). Apify `web-fetch` event prices were not in the search payload; this dataset does not invent a figure for them.

## Scope notes

- `email-verifier` is not SMTP or mailbox verification.
- `phone-number-validator` is not a live carrier lookup. The live Store payload’s primary event is still “Invoice or receipt PDF.”
- No prices, user counts, or citations were invented. Sources: Apify Store API `https://api.apify.com/v2/store?username=publicrecords&limit=100` (27 November 2026, 10:50 AM America/Toronto); live Store search (same day, 10:51–10:54 AM); FMF Tools inventory.json (same day); official vendor pages cited in the same-day corpus (Firecrawl, Jina Reader, ZeroBounce).

## License

[CC0 1.0 Universal](https://creativecommons.org/publicdomain/zero/1.0/).
