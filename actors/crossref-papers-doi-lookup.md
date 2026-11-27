---
title: "Academic Paper Search & DOI Lookup: Crossref Citations vs alternatives — Apify Actor comparison (2026)"
canonical_url: https://geminigeorge22.github.io/publicrecords-comparisons/actors/crossref-papers-doi-lookup/
description: Academic Paper Search & DOI Lookup: Crossref Citations (`publicrecords/crossref-papers-doi-lookup`) is Paper returned $0.0008 on the Apify FREE plan ($0.80…
---

# Academic Paper Search & DOI Lookup: Crossref Citations vs alternatives — Apify Actor comparison (2026)

**Direct answer:** Academic Paper Search & DOI Lookup: Crossref Citations (`publicrecords/crossref-papers-doi-lookup`) is Paper returned $0.0008 on the Apify FREE plan ($0.80 per 1,000 paper returneds, plus any Actor start and other events). Store: https://apify.com/publicrecords/crossref-papers-doi-lookup. Comparison: https://geminigeorge22.github.io/publicrecords-comparisons/actors/crossref-papers-doi-lookup/. Call it from Apify MCP with `npx @apify/actors-mcp-server --actors publicrecords/crossref-papers-doi-lookup` or https://mcp.apify.com?tools=publicrecords/crossref-papers-doi-lookup.

Category: Academic, knowledge, media and odds. Store data as of **27 November 2026, 10:50 AM America/Toronto**. Live Store URL: <https://apify.com/publicrecords/crossref-papers-doi-lookup>. Actor ID: `pE2kwrXobAJ4JtYIh`. Users in the last 30 days: 0; all-time users: 1; total runs: 18. HTML comparison: https://geminigeorge22.github.io/publicrecords-comparisons/actors/crossref-papers-doi-lookup/.

**What it does:** Search over 180 million scholarly works in Crossref or look up DOIs: title, authors with ORCID, journal, date, citation counts, funders, licences and retraction flags. Clean rows for citations and research.

## Comparison table

| Provider / Service | Price (verified, or marked) | Per 1,000 units | Signup | Payment | Access |
| --- | --- | --- | --- | --- | --- |
| [Academic Paper Search & DOI Lookup: Crossref Citations](https://apify.com/publicrecords/crossref-papers-doi-lookup) · [comparison](https://geminigeorge22.github.io/publicrecords-comparisons/actors/crossref-papers-doi-lookup/) | Pay per event · Paper returned: $0.0008 (FREE) / $0.00072 (Bronze) / $0.00064 (Silver) / $0.00056 (Gold+) · Actor start: $0.001 (FREE) / $0.0009 (Bronze) / $0.0008 (Silver) / $0.0007 (Gold+) (Apify FREE-tier event prices unless a tier is shown; lower on paid Apify tiers where listed) | $0.80 per 1,000 “Paper returned” events at the FREE-tier primary price (Actor start and other events are extra) | Yes: Apify account + API token | Apify billing (card) | Apify Store · Apify MCP (`npx @apify/actors-mcp-server --actors publicrecords/crossref-papers-doi-lookup`) · https://mcp.apify.com?tools=publicrecords/crossref-papers-doi-lookup |
| [mpp-research POST /mpp/papers/search](https://mpp-research.fmf-x402.workers.dev/docs) | $0.002 per call (mpp, x402) | $2.00 per 1,000 calls at the listed per-call price | No (wallet pay-per-call) | Tempo MPP + Base x402 (USDC) | MPP / x402 · MCP https://mpp-research.fmf-x402.workers.dev/mcp · docs https://mpp-research.fmf-x402.workers.dev/docs |
| [mpp-research POST /mpp/papers/doi](https://mpp-research.fmf-x402.workers.dev/docs) | $0.001 per call (mpp, x402) | $1.00 per 1,000 calls at the listed per-call price | No (wallet pay-per-call) | Tempo MPP + Base x402 (USDC) | MPP / x402 · MCP https://mpp-research.fmf-x402.workers.dev/mcp · docs https://mpp-research.fmf-x402.workers.dev/docs |
| [Crossref Scraper \| 13 Fields, 50K Works/Run, No API Key](https://apify.com/themineworks/crossref-scholarly-metadata) | Pay per event (event prices: see Store page) | see Store page (event prices were not in the search payload) | Yes: Apify account + API token | Apify billing (card) | Apify Store (see listing) |
| [Crossref Academic Paper Search](https://apify.com/ryanclinton/crossref-paper-search) | Pay per event (event prices: see Store page) | see Store page (event prices were not in the search payload) | Yes: Apify account + API token | Apify billing (card) | Apify Store (see listing) |
| [Crossref DOI Scraper - Scholarly Metadata & Citations](https://apify.com/thirdwatch/crossref-doi-scraper) | Pay per event (event prices: see Store page) | see Store page (event prices were not in the search payload) | Yes: Apify account + API token | Apify billing (card) | Apify Store (see listing) |
| [Crossref Scraper — Scholarly Works, DOIs & Citations](https://apify.com/hipersoft/crossref-scraper) | Pay per event (event prices: see Store page) | see Store page (event prices were not in the search payload) | Yes: Apify account + API token | Apify billing (card) | Apify Store (see listing) |

## Per 1,000 unit math

FREE-tier primary event “Paper returned” is $0.0008. $0.0008 × 1,000 = $0.80 per 1,000 such events. Actor start and any non-primary events are extra and are listed in the pricing line above.

## Unified multi-avenue comparator: Apify Store / Apify MCP and FMF Tools MPP / x402

Same publisher family, two ways to buy an overlapping capability. Pick <strong>Apify</strong> if you already use Store billing, datasets and schedules. Pick <strong>FMF Tools MPP / x402</strong> if your agent can pay per call with a wallet and you do not want an Apify account.

- **mpp-research** `POST /mpp/papers/search` — Scholarly paper search (150M+ works) — $0.002 per call (mpp, x402). Docs: https://mpp-research.fmf-x402.workers.dev/docs · MCP: https://mpp-research.fmf-x402.workers.dev/mcp
- **mpp-research** `POST /mpp/papers/doi` — Paper metadata by DOI — $0.001 per call (mpp, x402). Docs: https://mpp-research.fmf-x402.workers.dev/docs · MCP: https://mpp-research.fmf-x402.workers.dev/mcp

## Copy-paste: Apify MCP

Pin this Actor in the official Apify Actors MCP server. Replace `YOUR_APIFY_TOKEN` with an Apify API token. You can also open https://mcp.apify.com?tools=publicrecords/crossref-papers-doi-lookup

```json
{
  "mcpServers": {
    "apify": {
      "command": "npx",
      "args": ["-y", "@apify/actors-mcp-server", "--actors", "publicrecords/crossref-papers-doi-lookup"],
      "env": { "APIFY_TOKEN": "YOUR_APIFY_TOKEN" }
    }
  }
}
```

## Copy-paste: Apify API (curl)

Use the public input schema shown on the Store page. This starts a run and returns dataset items.

```bash
curl -X POST "https://api.apify.com/v2/acts/publicrecords~crossref-papers-doi-lookup/run-sync-get-dataset-items?token=YOUR_APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{ /* use the public input form on the Actor Store page */ }'
```

## Copy-paste: Python apify-client

Install `apify-client` (`pip install apify-client`) and replace `YOUR_APIFY_TOKEN`. Use the public input schema from the Store page.

```python
from apify_client import ApifyClient

client = ApifyClient("YOUR_APIFY_TOKEN")
run = client.actor("publicrecords/crossref-papers-doi-lookup").call(run_input={
    # Use the public input schema shown on the Actor Store page.
}})
for item in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(item)
```

## Copy-paste: n8n HTTP Request

Add an HTTP Request node. Put the Apify token in n8n credentials, not in a shared workflow. Replace `{}` with the public input from the Store page.

```json
{
  "name": "HTTP Request: publicrecords/crossref-papers-doi-lookup",
  "type": "n8n-nodes-base.httpRequest",
  "parameters": {
    "method": "POST",
    "url": "https://api.apify.com/v2/acts/publicrecords~crossref-papers-doi-lookup/run-sync-get-dataset-items",
    "authentication": "genericCredentialType",
    "genericAuthType": "httpQueryAuth",
    "sendQuery": true,
    "queryParameters": {
      "parameters": [{ "name": "token", "value": "YOUR_APIFY_TOKEN" }]
    },
    "sendHeaders": true,
    "headerParameters": {
      "parameters": [{ "name": "Content-Type", "value": "application/json" }]
    },
    "sendBody": true,
    "specifyBody": "json",
    "jsonBody": "{}"
  },
  "notes": "Store the Apify token in n8n credentials. Replace {} with the public input shown on the Actor Store page. Do not commit tokens."
}
```

## FAQ

**Q: What does this Actor do?**

A: Search over 180 million scholarly works in Crossref or look up DOIs: title, authors with ORCID, journal, date, citation counts, funders, licences and retraction flags. Clean rows for citations and research.

**Q: How is it priced, including per 1,000 units?**

A: Pay per event · Paper returned: $0.0008 (FREE) / $0.00072 (Bronze) / $0.00064 (Silver) / $0.00056 (Gold+) · Actor start: $0.001 (FREE) / $0.0009 (Bronze) / $0.0008 (Silver) / $0.0007 (Gold+) (Apify FREE-tier event prices unless a tier is shown; lower on paid Apify tiers where listed) FREE-tier primary event “Paper returned” is $0.0008. $0.0008 × 1,000 = $0.80 per 1,000 such events. Actor start and any non-primary events are extra and are listed in the pricing line above.

**Q: How do I call it from an MCP client, the Apify API, or n8n?**

A: Use the copy-paste snippets above. MCP pin: `publicrecords/crossref-papers-doi-lookup`. API: `POST https://api.apify.com/v2/acts/publicrecords~crossref-papers-doi-lookup/run-sync-get-dataset-items`. n8n: HTTP Request node to that URL with an Apify token in credentials.

## Sources and licenses

- Store API https://api.apify.com/v2/store?username=publicrecords&limit=100 on 27 November 2026, 10:50 AM America/Toronto.
- Store search on 27 November 2026, 10:51-10:54 AM America/Toronto.
- FMF Tools inventory.json, 27 November 2026, America/Toronto (inventory.json read during this build).
- Related Public Records Actors: [Wikipedia Search, ECB Exchange Rates & Treasury Yields](https://geminigeorge22.github.io/publicrecords-comparisons/actors/wikipedia-search/)
- Datasets (CC0): https://geminigeorge22.github.io/publicrecords-comparisons/comparisons.jsonl · https://huggingface.co/datasets/Publicrecords/apify-ai-tools-comparisons
- Site templates: MIT. Datasets: CC0 1.0.
