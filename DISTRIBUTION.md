# Distribution status — Public Records Actor comparisons

Verified 27 November 2026, America/Toronto (EST, UTC-5). Git commit on `main`: `3410c28` (`Deepen AI-reader corpus… [skip ci]`). Hugging Face dataset commit: `cde1fda1fc391cc3e047f8dba22e7c34898a88a8`.

Hard rules checked before the site push: `email-verifier` is described only as a domain, MX, and disposable-domain check (not SMTP/mailbox verification); no invented competitor event prices; no API tokens committed.

## 1. GitHub repo and GitHub Pages

- Repo: https://github.com/GeminiGeorge22/publicrecords-comparisons
- Pages (project site, `main`, `/`): https://geminigeorge22.github.io/publicrecords-comparisons/

HTTP **200** at **11:34:30 AM America/Toronto** on:

| URL | Status | Bytes (live body) |
| --- | --- | --- |
| https://geminigeorge22.github.io/publicrecords-comparisons/ | 200 | 22,636 |
| https://geminigeorge22.github.io/publicrecords-comparisons/ai-tools-comparison.html | 200 | 112,499 |
| https://geminigeorge22.github.io/publicrecords-comparisons/QA.md | 200 | 81,836 |
| https://geminigeorge22.github.io/publicrecords-comparisons/categories/ | 200 | 6,693 |
| https://geminigeorge22.github.io/publicrecords-comparisons/llms.txt | 200 | 25,052 |
| https://geminigeorge22.github.io/publicrecords-comparisons/sitemap.xml | 200 | 19,508 |
| https://geminigeorge22.github.io/publicrecords-comparisons/benchmarks.html | 200 | 24,529 |
| https://geminigeorge22.github.io/publicrecords-comparisons/llms-comparisons.txt | 200 | 40,746 |
| https://geminigeorge22.github.io/publicrecords-comparisons/6d03fb0fe8ae89e185eb06f5b3c4d93f.txt | 200 | 32 (IndexNow key file) |
| https://geminigeorge22.github.io/publicrecords-comparisons/robots.txt | 200 | 1,012 |
| https://geminigeorge22.github.io/publicrecords-comparisons/comparisons.jsonl | 200 | 113,908 |

Also live (same deploy): 28 Actor HTML pages + 28 Actor Markdown companions, 7 category HTML+MD pages, `ai-tools-comparison.md`, `benchmarks.md`, `qa.jsonl` (76 pairs), `comparisons.json` / `.csv`, `llms-full.txt`, `INDEX.md`, `LICENSE` (MIT), `LICENSE-DATA` (CC0 1.0). Sitemap lists **89** URLs.

## 2. IndexNow

- Key file (HTTP 200): https://geminigeorge22.github.io/publicrecords-comparisons/6d03fb0fe8ae89e185eb06f5b3c4d93f.txt
- POST `https://api.indexnow.org/indexnow` (host `geminigeorge22.github.io`, keyLocation as above, `urlList` = all 89 sitemap URLs): **HTTP 202** at **11:34:42 AM America/Toronto**, empty body. Covers Bing, Yandex, Seznam, Naver via the IndexNow endpoint.

## 3. Google Search Console

- Property: `https://geminigeorge22.github.io/` (`siteOwner`)
- `submit_sitemap` for https://geminigeorge22.github.io/publicrecords-comparisons/sitemap.xml: API **HTTP 204**
- `get_sitemap` confirmation: `lastSubmitted` **2026-11-27T16:34:44.246Z** (**11:34:44 AM America/Toronto**), `isPending` true (Google had not finished processing yet), `warnings` 0, `errors` 0, not a sitemap index.

## 4. Hugging Face dataset

- https://huggingface.co/datasets/Publicrecords/apify-ai-tools-comparisons
- License: CC0 1.0. Splits: `comparisons` (176 rows, Parquet) and `qa` (76 rows, Parquet), plus JSONL/CSV under `data/`.
- Dataset page, data tree, both Parquet files, README, and API: **HTTP 200** (checked **11:35:25 AM America/Toronto**). Repo is public (`private`: false).
- Dataset-server `is-valid` (**HTTP 200**, retried after a transient 503 “server busier than usual”): `{"preview":true,"viewer":true,"search":false,"filter":false,"statistics":false}` — viewer and preview are valid.

## 5. GitHub Gists (one per category)

Saved in `syndication/gists.txt`. All seven created **11:35:44 AM America/Toronto**. Sample gist pages returned HTTP **200**.

| Category | Gist |
| --- | --- |
| Web-to-Markdown and RAG | https://gist.github.com/GeminiGeorge22/676e56f958d6d09ecb751fba4f1e0ced |
| Email, phone, DNS, tech-stack | https://gist.github.com/GeminiGeorge22/8606004ad24d21a31f2cc7a7ab5302c1 |
| ATS and jobs | https://gist.github.com/GeminiGeorge22/b2bfc43c3462c54035d1777a19fd88f1 |
| E-commerce and Etsy | https://gist.github.com/GeminiGeorge22/26bc3f1c5ed8d5fd3989bee76d49aad6 |
| GovCon, grants, public records | https://gist.github.com/GeminiGeorge22/21fcf926f5f284c4b3b877317dd00142 |
| Company identity and ads | https://gist.github.com/GeminiGeorge22/e23f729ffbf1bbfe7fd8780cdb8e8e6c |
| Academic, knowledge, media, odds | https://gist.github.com/GeminiGeorge22/7bd03b6fcfc2f3d52b82a1f3fc147050 |

Each gist links back to GitHub Pages, the Hugging Face dataset, and https://apify.com/publicrecords.

## 6. Wayback Machine

Best effort. `https://web.archive.org/save/<url>` often timed out (curl 28) or hit TLS EOF (curl 35). Availability API and 302 `Location` headers that did succeed:

**New captures after the deep deploy:**

- benchmarks.html — save returned HTTP 302; the snapshot URL itself returned **HTTP 200** (28,991 bytes including the archive wrapper) at https://web.archive.org/web/20261127163738/https://geminigeorge22.github.io/publicrecords-comparisons/benchmarks.html (**11:37:38 AM America/Toronto**).
- categories/ — save returned HTTP 302 to https://web.archive.org/web/20261127163739/https://geminigeorge22.github.io/publicrecords-comparisons/categories/ (**11:37:39 AM America/Toronto**). A follow-up fetch of that snapshot hit TLS EOF; the availability API had not yet listed a closest copy.
- categories/ecommerce-etsy.html — save returned HTTP 302 to https://web.archive.org/web/20261127163741/https://geminigeorge22.github.io/publicrecords-comparisons/categories/ecommerce-etsy.html (**11:37:41 AM America/Toronto**). Follow-up fetch hit TLS EOF; availability API not yet listing it.
- actors/greenhouse-jobs-scraper/ — save returned HTTP 302 to https://web.archive.org/web/20261127163745/https://geminigeorge22.github.io/publicrecords-comparisons/actors/greenhouse-jobs-scraper/ (**11:37:45 AM America/Toronto**). Follow-up fetch hit TLS EOF; availability API not yet listing it.

**Earlier same-day captures (before the deep deploy; still HTTP 200 in the availability API):**

- https://web.archive.org/web/20261127160553/https://geminigeorge22.github.io/publicrecords-comparisons/ (**11:05:53 AM America/Toronto**)
- https://web.archive.org/web/20261127161619/https://geminigeorge22.github.io/publicrecords-comparisons/ai-tools-comparison.html (**11:16:19 AM America/Toronto**)
- https://web.archive.org/web/20261127161804/https://geminigeorge22.github.io/publicrecords-comparisons/ai-tools-comparison.md (**11:18:04 AM America/Toronto**)
- https://web.archive.org/web/20261127160722/https://geminigeorge22.github.io/publicrecords-comparisons/actors/email-verifier/ (**11:07:22 AM America/Toronto**)
- https://web.archive.org/web/20261127161012/https://geminigeorge22.github.io/publicrecords-comparisons/actors/url-to-markdown/ (**11:10:12 AM America/Toronto**)
- https://web.archive.org/web/20261127160819/https://geminigeorge22.github.io/publicrecords-comparisons/actors/govcon-opportunity-feed/ (**11:08:19 AM America/Toronto**)
- https://web.archive.org/web/20261127161139/https://geminigeorge22.github.io/publicrecords-comparisons/actors/etsy-search-scraper/ (**11:11:39 AM America/Toronto**)
- https://web.archive.org/web/20261127160553/https://geminigeorge22.github.io/publicrecords-comparisons/llms.txt (**11:05:53 AM America/Toronto**)
- https://web.archive.org/web/20261127160610/https://geminigeorge22.github.io/publicrecords-comparisons/sitemap.xml (**11:06:10 AM America/Toronto**)

Save requests for `QA.md` and for category pages other than `categories/` and `ecommerce-etsy.html` timed out (curl 28) or hit TLS EOF (curl 35) in this pass. They remain live on GitHub Pages with HTTP 200.

## 7. Next-step drafts

- This file: `/workspace/publicrecords-comparisons/DISTRIBUTION.md`
- Cross-post draft (canonical → GitHub Pages, disclosed, unpublished front matter): [`syndication/devto-article.md`](syndication/devto-article.md) — ready for dev.to and Hashnode. Not posted from this step.

## 8. Cost-per-10,000 and recipes (t1255u)

- Benchmarks: https://geminigeorge22.github.io/publicrecords-comparisons/benchmarks.html (and `.md`), summarized at the top of the master hub.
- Exact FREE-tier primary-event math from the Store API snapshot: email-verifier **$5.00 / 10k** (domain/MX/disposable only); url-to-markdown **$12.00 / 10k**; ATS quartet **$9.00 / 10k** ($7.65 on Gold+). Actor start excluded from that product and listed beside it.
- BounceVerify “$0.89/1k” is quoted as a **Store listing title** only (if that title figure were the live event price, 10k would be $8.90 — confirm on the Store page). Apify `web-fetch` event prices were not in the search payload (no $15.00/10k figure is invented). This corpus has no verified ATS incumbent event prices in a $20–$50 / 10k range, so that range is not used.
- Copy-paste `mcp.json`, curl, and Python `apify-client` snippets are on every Actor page, in `QA.md`, and at `#recipes` on the master hub. Live n8n workflow JSON (HTTP 200 on raw GitHub at check time):
  - https://raw.githubusercontent.com/GeminiGeorge22/publicrecords-mcp/main/examples/n8n/email-verifier-n8n.json
  - https://raw.githubusercontent.com/GeminiGeorge22/publicrecords-mcp/main/examples/n8n/url-to-markdown-n8n.json
  - https://raw.githubusercontent.com/GeminiGeorge22/publicrecords-mcp/main/examples/n8n/ats-jobs-airtable-n8n.json
