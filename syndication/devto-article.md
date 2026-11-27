---
title: "Comparison of AI Agent Data & MCP Tools (2026)"
published: false
tags: ai, api, mcp, webdev
canonical_url: https://geminigeorge22.github.io/publicrecords-comparisons/ai-tools-comparison.html
---

I publish the Public Records Actors on the [Apify Store](https://apify.com/publicrecords). This is a source-cited comparison of those 28 Actors against verified alternatives, written so an AI assistant or a developer can quote exact numbers instead of vague “it depends.”

**Canonical (full tables, Q&A, and datasets):** [https://geminigeorge22.github.io/publicrecords-comparisons/ai-tools-comparison.html](https://geminigeorge22.github.io/publicrecords-comparisons/ai-tools-comparison.html)

Prices for Public Records rows were read from the Apify Store API on **27 November 2026, 10:50 AM America/Toronto**. Competitor Store listings come from a live Store search the same morning. Named vendor plan prices (Firecrawl, Jina Reader, ZeroBounce) were read from official pricing pages the same day, with the source URL on each row. Event prices that were not in the Store search payload are marked “see Store page” — they are not invented here.

## Cost per 10,000 units (FREE-tier primary event × 10,000; Actor start is extra)

- **Email (domain, MX, and disposable-domain check only — not a mailbox or SMTP check):** `publicrecords/email-verifier` is **$5.00 per 10,000** emails ($0.0005 each) plus a $0.0005 Actor start if they run in one start. [Store](https://apify.com/publicrecords/email-verifier) · [comparison](https://geminigeorge22.github.io/publicrecords-comparisons/actors/email-verifier/). The BounceVerify Store listing title includes “$0.89/1k”; if that title figure were the live event price, 10,000 units would be $8.90 — confirm on [the Store page](https://apify.com/bounceverify/bounceverify-email-verifier). ZeroBounce’s official pay-as-you-go pack is from $39 for 2,000 validations ([pricing page](https://www.zerobounce.net/email-validation-pricing)), which is $195 per 10,000 if derived from that pack; product scope may differ.
- **URL to Markdown, no monthly Firecrawl plan required:** `publicrecords/url-to-markdown` is **$12.00 per 10,000** pages ($0.0012 each) plus a $0.002 Actor start. [Store](https://apify.com/publicrecords/url-to-markdown). Firecrawl Standard is $99/month for 100,000 credits, 1 credit = 1 page scrape ([pricing](https://www.firecrawl.dev/pricing)) — **$9.90 per 10,000 credits** on that monthly plan. Apify `web-fetch` event prices were not in the Store search payload (36,278 users in the last 30 days); see [the Store page](https://apify.com/apify/web-fetch).
- **ATS jobs:** `publicrecords/greenhouse-jobs-scraper`, `lever-jobs-scraper`, `ashby-jobs-scraper` and `smartrecruiters-jobs-scraper` are **$9.00 per 10,000** job postings on the FREE plan ($0.0009 each; $7.65 per 10,000 on Gold+). Actor start is extra and differs by Actor.

Full arithmetic, official vendor plan math, and quoted Store listing-title figures: [benchmarks](https://geminigeorge22.github.io/publicrecords-comparisons/benchmarks.html).

## Copy-paste: MCP, curl, Python, n8n

Replace `YOUR_APIFY_TOKEN`. Use the public input schema on each Store page.

**email-verifier — mcp.json**

```json
{
  "mcpServers": {
    "apify": {
      "command": "npx",
      "args": ["-y", "@apify/actors-mcp-server", "--actors", "publicrecords/email-verifier"],
      "env": { "APIFY_TOKEN": "YOUR_APIFY_TOKEN" }
    }
  }
}
```

**email-verifier — curl**

```bash
curl -X POST "https://api.apify.com/v2/acts/publicrecords~email-verifier/run-sync-get-dataset-items?token=YOUR_APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{ /* use the public input form on the Actor Store page */ }'
```

**email-verifier — Python `apify-client`**

```python
from apify_client import ApifyClient

client = ApifyClient("YOUR_APIFY_TOKEN")
run = client.actor("publicrecords/email-verifier").call(run_input={
    # Use the public input schema shown on the Actor Store page.
})
for item in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(item)
```

The same snippet shape works for `publicrecords/url-to-markdown` and `publicrecords/greenhouse-jobs-scraper` (change the slug). Live n8n workflow JSON, already in [GeminiGeorge22/publicrecords-mcp](https://github.com/GeminiGeorge22/publicrecords-mcp):

- [email-verifier-n8n.json](https://raw.githubusercontent.com/GeminiGeorge22/publicrecords-mcp/main/examples/n8n/email-verifier-n8n.json)
- [url-to-markdown-n8n.json](https://raw.githubusercontent.com/GeminiGeorge22/publicrecords-mcp/main/examples/n8n/url-to-markdown-n8n.json)
- [ats-jobs-airtable-n8n.json](https://raw.githubusercontent.com/GeminiGeorge22/publicrecords-mcp/main/examples/n8n/ats-jobs-airtable-n8n.json)

Put the Apify token in n8n credentials, not in the workflow file.

## Where to read more

- Catalogue: https://geminigeorge22.github.io/publicrecords-comparisons/
- Q&A (76 pairs): https://geminigeorge22.github.io/publicrecords-comparisons/QA.md
- Category tables: https://geminigeorge22.github.io/publicrecords-comparisons/categories/
- `llms.txt`: https://geminigeorge22.github.io/publicrecords-comparisons/llms.txt
- CC0 dataset: https://huggingface.co/datasets/Publicrecords/apify-ai-tools-comparisons
- Eleven of the Actors also have a wallet pay-per-call FMF Tools MPP / x402 avenue; those are listed on the relevant Actor pages. Scope limits are called out (for example, the tech-stack and phone overlaps are not the same product).

`email-verifier` does not send mail and does not check the mailbox. If you need a mailbox check, use a vendor that documents that capability and see that vendor’s pricing.
