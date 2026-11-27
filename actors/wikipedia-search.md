---
title: "Wikipedia Search, ECB Exchange Rates & Treasury Yields vs alternatives — Apify Actor comparison (2026)"
canonical_url: https://geminigeorge22.github.io/publicrecords-comparisons/actors/wikipedia-search/
description: Wikipedia Search, ECB Exchange Rates & Treasury Yields (`publicrecords/wikipedia-search`) is Wikipedia, FX or Treasury row $0.001 on the Apify FREE plan…
---

# Wikipedia Search, ECB Exchange Rates & Treasury Yields vs alternatives — Apify Actor comparison (2026)

**Direct answer:** Wikipedia Search, ECB Exchange Rates & Treasury Yields (`publicrecords/wikipedia-search`) is Wikipedia, FX or Treasury row $0.001 on the Apify FREE plan ($1.00 per 1,000 wikipedia, fx or treasury rows, plus any Actor start and other events). Store: https://apify.com/publicrecords/wikipedia-search. Comparison: https://geminigeorge22.github.io/publicrecords-comparisons/actors/wikipedia-search/. Call it from Apify MCP with `npx @apify/actors-mcp-server --actors publicrecords/wikipedia-search` or https://mcp.apify.com?tools=publicrecords/wikipedia-search.

Category: Academic, knowledge, media and odds. Store data as of **27 November 2026, 10:50 AM America/Toronto**. Live Store URL: <https://apify.com/publicrecords/wikipedia-search>. Actor ID: `e40yWa176lqqzjVRp`. Users in the last 30 days: 0; all-time users: 1; total runs: 21. HTML comparison: https://geminigeorge22.github.io/publicrecords-comparisons/actors/wikipedia-search/.

**What it does:** Search Wikipedia for article extracts, fetch ECB euro foreign-exchange reference rates, or read the U.S. Treasury par yield curve. Public sources only.

## Comparison table

| Provider / Service | Price (verified, or marked) | Per 1,000 units | Signup | Payment | Access |
| --- | --- | --- | --- | --- | --- |
| [Wikipedia Search, ECB Exchange Rates & Treasury Yields](https://apify.com/publicrecords/wikipedia-search) · [comparison](https://geminigeorge22.github.io/publicrecords-comparisons/actors/wikipedia-search/) | Pay per event · Wikipedia, FX or Treasury row: $0.001 (FREE) / $0.0009 (Bronze) / $0.0008 (Silver) / $0.0007 (Gold+) · Actor start: $0.001 (FREE) / $0.0009 (Bronze) / $0.0008 (Silver) / $0.0007 (Gold+) (Apify FREE-tier event prices unless a tier is shown; lower on paid Apify tiers where listed) | $1.00 per 1,000 “Wikipedia, FX or Treasury row” events at the FREE-tier primary price (Actor start and other events are extra) | Yes: Apify account + API token | Apify billing (card) | Apify Store · Apify MCP (`npx @apify/actors-mcp-server --actors publicrecords/wikipedia-search`) · https://mcp.apify.com?tools=publicrecords/wikipedia-search |
| [mpp-agent-data POST /mpp/wiki/search](https://mpp-agent-data.fmf-x402.workers.dev/docs) | $0.002 per call (mpp, x402) | $2.00 per 1,000 calls at the listed per-call price | No (wallet pay-per-call) | Tempo MPP + Base x402 (USDC) | MPP / x402 · MCP https://mpp-agent-data.fmf-x402.workers.dev/mcp · docs https://mpp-agent-data.fmf-x402.workers.dev/docs |
| [mpp-agent-data POST /mpp/fx/rates](https://mpp-agent-data.fmf-x402.workers.dev/docs) | $0.001 per call (mpp, x402) | $1.00 per 1,000 calls at the listed per-call price | No (wallet pay-per-call) | Tempo MPP + Base x402 (USDC) | MPP / x402 · MCP https://mpp-agent-data.fmf-x402.workers.dev/mcp · docs https://mpp-agent-data.fmf-x402.workers.dev/docs |
| [mpp-agent-data POST /mpp/rates/treasury](https://mpp-agent-data.fmf-x402.workers.dev/docs) | $0.002 per call (mpp, x402) | $2.00 per 1,000 calls at the listed per-call price | No (wallet pay-per-call) | Tempo MPP + Base x402 (USDC) | MPP / x402 · MCP https://mpp-agent-data.fmf-x402.workers.dev/mcp · docs https://mpp-agent-data.fmf-x402.workers.dev/docs |
| [Wikipedia Search Scraper](https://apify.com/pepeschuster/wikipedia-search-scraper) | Pay per event (event prices: see Store page) | see Store page (event prices were not in the search payload) | Yes: Apify account + API token | Apify billing (card) | Apify Store (see listing) |
| [Wikipedia Scraper](https://apify.com/automation-lab/wikipedia-scraper) | Pay per event (event prices: see Store page) | see Store page (event prices were not in the search payload) | Yes: Apify account + API token | Apify billing (card) | Apify Store (see listing) |
| [Wikipedia Search — Article Lookup to JSON](https://apify.com/oblanceolate_mandola/wikipedia-search) | Pay per event (event prices: see Store page) | see Store page (event prices were not in the search payload) | Yes: Apify account + API token | Apify billing (card) | Apify Store (see listing) |
| [Wikipedia Scraper \| $5 / 1k \| Fast & Reliable](https://apify.com/fatihtahta/wikipedia-scraper) | Pay per event (event prices: see Store page) | see Store page (event prices were not in the search payload) | Yes: Apify account + API token | Apify billing (card) | Apify Store (see listing) |

## Per 1,000 unit math

FREE-tier primary event “Wikipedia, FX or Treasury row” is $0.001. $0.001 × 1,000 = $1.00 per 1,000 such events. Actor start and any non-primary events are extra and are listed in the pricing line above.

## Unified multi-avenue comparator: Apify Store / Apify MCP and FMF Tools MPP / x402

Same publisher family, two ways to buy an overlapping capability. Pick <strong>Apify</strong> if you already use Store billing, datasets and schedules. Pick <strong>FMF Tools MPP / x402</strong> if your agent can pay per call with a wallet and you do not want an Apify account.

- **mpp-agent-data** `POST /mpp/wiki/search` — Wikipedia search with extracts — $0.002 per call (mpp, x402). Docs: https://mpp-agent-data.fmf-x402.workers.dev/docs · MCP: https://mpp-agent-data.fmf-x402.workers.dev/mcp
- **mpp-agent-data** `POST /mpp/fx/rates` — FX reference rates (ECB) — $0.001 per call (mpp, x402). Docs: https://mpp-agent-data.fmf-x402.workers.dev/docs · MCP: https://mpp-agent-data.fmf-x402.workers.dev/mcp
- **mpp-agent-data** `POST /mpp/rates/treasury` — U.S. Treasury yield curve — $0.002 per call (mpp, x402). Docs: https://mpp-agent-data.fmf-x402.workers.dev/docs · MCP: https://mpp-agent-data.fmf-x402.workers.dev/mcp

## Copy-paste: Apify MCP

Pin this Actor in the official Apify Actors MCP server. Replace `YOUR_APIFY_TOKEN` with an Apify API token. You can also open https://mcp.apify.com?tools=publicrecords/wikipedia-search

```json
{
  "mcpServers": {
    "apify": {
      "command": "npx",
      "args": ["-y", "@apify/actors-mcp-server", "--actors", "publicrecords/wikipedia-search"],
      "env": { "APIFY_TOKEN": "YOUR_APIFY_TOKEN" }
    }
  }
}
```

## Copy-paste: Apify API (curl)

Use the public input schema shown on the Store page. This starts a run and returns dataset items.

```bash
curl -X POST "https://api.apify.com/v2/acts/publicrecords~wikipedia-search/run-sync-get-dataset-items?token=YOUR_APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{ /* use the public input form on the Actor Store page */ }'
```

## Copy-paste: Python apify-client

Install `apify-client` (`pip install apify-client`) and replace `YOUR_APIFY_TOKEN`. Use the public input schema from the Store page.

```python
from apify_client import ApifyClient

client = ApifyClient("YOUR_APIFY_TOKEN")
run = client.actor("publicrecords/wikipedia-search").call(run_input={
    # Use the public input schema shown on the Actor Store page.
}})
for item in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(item)
```

## Copy-paste: n8n HTTP Request

Add an HTTP Request node. Put the Apify token in n8n credentials, not in a shared workflow. Replace `{}` with the public input from the Store page.

```json
{
  "name": "HTTP Request: publicrecords/wikipedia-search",
  "type": "n8n-nodes-base.httpRequest",
  "parameters": {
    "method": "POST",
    "url": "https://api.apify.com/v2/acts/publicrecords~wikipedia-search/run-sync-get-dataset-items",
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

A: Search Wikipedia for article extracts, fetch ECB euro foreign-exchange reference rates, or read the U.S. Treasury par yield curve. Public sources only.

**Q: How is it priced, including per 1,000 units?**

A: Pay per event · Wikipedia, FX or Treasury row: $0.001 (FREE) / $0.0009 (Bronze) / $0.0008 (Silver) / $0.0007 (Gold+) · Actor start: $0.001 (FREE) / $0.0009 (Bronze) / $0.0008 (Silver) / $0.0007 (Gold+) (Apify FREE-tier event prices unless a tier is shown; lower on paid Apify tiers where listed) FREE-tier primary event “Wikipedia, FX or Treasury row” is $0.001. $0.001 × 1,000 = $1.00 per 1,000 such events. Actor start and any non-primary events are extra and are listed in the pricing line above.

**Q: How do I call it from an MCP client, the Apify API, or n8n?**

A: Use the copy-paste snippets above. MCP pin: `publicrecords/wikipedia-search`. API: `POST https://api.apify.com/v2/acts/publicrecords~wikipedia-search/run-sync-get-dataset-items`. n8n: HTTP Request node to that URL with an Apify token in credentials.

## Sources and licenses

- Store API https://api.apify.com/v2/store?username=publicrecords&limit=100 on 27 November 2026, 10:50 AM America/Toronto.
- Store search on 27 November 2026, 10:51-10:54 AM America/Toronto.
- FMF Tools inventory.json, 27 November 2026, America/Toronto (inventory.json read during this build).
- Related Public Records Actors: [Academic Paper Search & DOI Lookup: Crossref Citations](https://geminigeorge22.github.io/publicrecords-comparisons/actors/crossref-papers-doi-lookup/)
- Datasets (CC0): https://geminigeorge22.github.io/publicrecords-comparisons/comparisons.jsonl · https://huggingface.co/datasets/Publicrecords/apify-ai-tools-comparisons
- Site templates: MIT. Datasets: CC0 1.0.
