# Public Records Actor comparisons

Factual, AI-reader-optimized comparison pages for 28 Public Records Actors on the [Apify Store](https://apify.com/publicrecords).

The master hub is **[Comparison of AI Agent Data & MCP Tools (2026)](https://geminigeorge22.github.io/publicrecords-comparisons/ai-tools-comparison.html)** ([Markdown edition](https://geminigeorge22.github.io/publicrecords-comparisons/ai-tools-comparison.md)). It places all 28 Actors alongside verified Store competitors and unified FMF Tools MPP / x402 avenues.

**Cost per 10,000 units** (FREE-tier primary event × 10,000, Store API 27 November 2026, 10:50 AM America/Toronto; Actor start extra): `email-verifier` **$5.00** (domain, MX, and disposable-domain check only — not a mailbox check); `url-to-markdown` **$12.00**; Greenhouse / Lever / Ashby / SmartRecruiters **$9.00** ($7.65 on Gold+). Full arithmetic, official vendor plan math, and quoted Store listing-title figures: [https://geminigeorge22.github.io/publicrecords-comparisons/benchmarks.html](https://geminigeorge22.github.io/publicrecords-comparisons/benchmarks.html). Competitor event prices that are not in this corpus are not invented.

Live Store prices, user counts, titles and competitor listings were read from the Apify Store API on 27 November 2026, 10:50 AM America/Toronto. FMF Tools MPP / x402 endpoint URLs and prices were read from inventory.json (27 November 2026, America/Toronto (inventory.json read during this build)). Named vendor plan prices, where shown, were read from official pricing pages on 27 November 2026 (official vendor pricing pages cited in the same-day comparison corpus). Nothing in the tables was invented.

## Licenses

- Site templates, CSS and builders (`build.py`, `build_deep.py`) are [MIT](LICENSE).
- Comparison datasets (`comparisons.json`, `comparisons.jsonl`, `comparisons.csv`, `qa.jsonl`, and the snapshots in `data/source/`) are [CC0 1.0](LICENSE-DATA).

## Files

- [`index.html`](index.html) — catalogue
- [`ai-tools-comparison.html`](ai-tools-comparison.html) — master comparison of AI agent data and MCP tools (2026)
- [`ai-tools-comparison.md`](ai-tools-comparison.md) — Markdown edition of the master comparison
- [`benchmarks.html`](benchmarks.html) / [`benchmarks.md`](benchmarks.md) — cost per 1,000 and 10,000 units
- [`actors/<slug>/index.html`](actors/) and [`actors/<slug>.md`](actors/) — one HTML + Markdown pair per Actor
- [`categories/`](categories/) — seven category comparison tables
- [`QA.md`](QA.md) and [`qa.jsonl`](qa.jsonl) — high-intent Q&A
- [`llms.txt`](llms.txt), [`llms-full.txt`](llms-full.txt), [`llms-comparisons.txt`](llms-comparisons.txt)
- [`comparisons.json`](comparisons.json), [`comparisons.jsonl`](comparisons.jsonl), [`comparisons.csv`](comparisons.csv)
- [`INDEX.md`](INDEX.md)
- [`robots.txt`](robots.txt) (allows GPTBot, OAI-SearchBot, ClaudeBot, PerplexityBot, CCBot, Google-Extended, and others, plus `*`)
- [`sitemap.xml`](sitemap.xml)

## Copy-paste recipes

Every Actor page has `mcp.json`, `curl`, Python `apify-client` and n8n HTTP Request snippets. Live n8n workflow JSON in [`GeminiGeorge22/publicrecords-mcp`](https://github.com/GeminiGeorge22/publicrecords-mcp):

- https://raw.githubusercontent.com/GeminiGeorge22/publicrecords-mcp/main/examples/n8n/email-verifier-n8n.json
- https://raw.githubusercontent.com/GeminiGeorge22/publicrecords-mcp/main/examples/n8n/url-to-markdown-n8n.json
- https://raw.githubusercontent.com/GeminiGeorge22/publicrecords-mcp/main/examples/n8n/ats-jobs-airtable-n8n.json

## Rebuild

```bash
python3 build.py
python3 build_deep.py
```

The builders read only the snapshots in `data/source/` (captured from the Store API and inventory.json). They do not push to GitHub and they do not print secrets.

## Publish target

GitHub Pages on the public repository `GeminiGeorge22/publicrecords-comparisons`, served at https://geminigeorge22.github.io/publicrecords-comparisons/.

## Scope notes

- `email-verifier` is a bulk domain, MX, and disposable-domain check. It does not send mail and it does not check the mailbox.
- `phone-number-validator` is not a live carrier lookup. The live Store payload’s primary event is still “Invoice or receipt PDF.”
