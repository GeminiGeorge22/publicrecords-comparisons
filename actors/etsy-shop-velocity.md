---
title: "Etsy Shop Daily Sales Tracker & Scraper vs alternatives — Apify Actor comparison (2026)"
canonical_url: https://geminigeorge22.github.io/publicrecords-comparisons/actors/etsy-shop-velocity/
description: Etsy Shop Daily Sales Tracker & Scraper (`publicrecords/etsy-shop-velocity`) is Shop row $0.003 on the Apify FREE plan ($3.00 per 1,000 shop rows, plus any…
---

# Etsy Shop Daily Sales Tracker & Scraper vs alternatives — Apify Actor comparison (2026)

**Direct answer:** Etsy Shop Daily Sales Tracker & Scraper (`publicrecords/etsy-shop-velocity`) is Shop row $0.003 on the Apify FREE plan ($3.00 per 1,000 shop rows, plus any Actor start and other events). Store: https://apify.com/publicrecords/etsy-shop-velocity. Comparison: https://geminigeorge22.github.io/publicrecords-comparisons/actors/etsy-shop-velocity/. Call it from Apify MCP with `npx @apify/actors-mcp-server --actors publicrecords/etsy-shop-velocity` or https://mcp.apify.com?tools=publicrecords/etsy-shop-velocity.

Category: E-commerce and Etsy intelligence. Store data as of **27 November 2026, 10:50 AM America/Toronto**. Live Store URL: <https://apify.com/publicrecords/etsy-shop-velocity>. Actor ID: `iSqAcbENkn1ZdUMm1`. Users in the last 30 days: 2; all-time users: 5; total runs: 1350. HTML comparison: https://geminigeorge22.github.io/publicrecords-comparisons/actors/etsy-shop-velocity/.

**What it does:** Daily sales for 370,000+ Etsy shops: sales per day, 7-day and 28-day sales and total sales, measured from each shop's public sales counter and dated. One row per shop, pay per shop.

## Comparison table

| Provider / Service | Price (verified, or marked) | Per 1,000 units | Signup | Payment | Access |
| --- | --- | --- | --- | --- | --- |
| [Etsy Shop Daily Sales Tracker & Scraper](https://apify.com/publicrecords/etsy-shop-velocity) · [comparison](https://geminigeorge22.github.io/publicrecords-comparisons/actors/etsy-shop-velocity/) | Pay per event · Shop row: $0.003 (FREE) / $0.00285 (Bronze) / $0.0027 (Silver) / $0.00255 (Gold+) · Actor start: $0.0001 (Apify FREE-tier event prices unless a tier is shown; lower on paid Apify tiers where listed) | $3.00 per 1,000 “Shop row” events at the FREE-tier primary price (Actor start and other events are extra) | Yes: Apify account + API token | Apify billing (card) | Apify Store · Apify MCP (`npx @apify/actors-mcp-server --actors publicrecords/etsy-shop-velocity`) · https://mcp.apify.com?tools=publicrecords/etsy-shop-velocity |
| [etsy-movers POST /etsy/movers/today](https://etsy-movers.fmf-x402.workers.dev/docs) | $0.01 per call (mpp, x402) | $10.00 per 1,000 calls at the listed per-call price | No (wallet pay-per-call) | Tempo MPP + Base x402 (USDC) | MPP / x402 · MCP https://etsy-movers.fmf-x402.workers.dev/mcp · docs https://etsy-movers.fmf-x402.workers.dev/docs |
| [Etsy Shop Details Scraper](https://apify.com/getdataforme/etsy-shop-details-scraper) | Pay per event (event prices: see Store page) | see Store page (event prices were not in the search payload) | Yes: Apify account + API token | Apify billing (card) | Apify Store (see listing) |
| [Etsy Shop Scraper: Listings, Reviews & Sales](https://apify.com/epicscrapers/etsy-shop-scraper) | Pay per event (event prices: see Store page) | see Store page (event prices were not in the search payload) | Yes: Apify account + API token | Apify billing (card) | Apify Store (see listing) |
| [Etsy Shop Scraper](https://apify.com/axlymxp/etsy-shop-scraper) | Pay per event (event prices: see Store page) | see Store page (event prices were not in the search payload) | Yes: Apify account + API token | Apify billing (card) | Apify Store (see listing) |
| [Etsy Shop & Seller Scraper — Find Shops by Niche (Bulk)](https://apify.com/yumitori/etsy-shop-finder) | Pay per event (event prices: see Store page) | see Store page (event prices were not in the search payload) | Yes: Apify account + API token | Apify billing (card) | Apify Store (see listing) |

## Per 1,000 unit math

FREE-tier primary event “Shop row” is $0.003. $0.003 × 1,000 = $3.00 per 1,000 such events. Actor start and any non-primary events are extra and are listed in the pricing line above.

## Unified multi-avenue comparator: Apify Store / Apify MCP and FMF Tools MPP / x402

Same publisher family, two ways to buy an overlapping capability. Pick <strong>Apify</strong> if you already use Store billing, datasets and schedules. Pick <strong>FMF Tools MPP / x402</strong> if your agent can pay per call with a wallet and you do not want an Apify account.

- **etsy-movers** `POST /etsy/movers/today` — Today’s fastest-growing Etsy shops — $0.01 per call (mpp, x402). Docs: https://etsy-movers.fmf-x402.workers.dev/docs · MCP: https://etsy-movers.fmf-x402.workers.dev/mcp

## Copy-paste: Apify MCP

Pin this Actor in the official Apify Actors MCP server. Replace `YOUR_APIFY_TOKEN` with an Apify API token. You can also open https://mcp.apify.com?tools=publicrecords/etsy-shop-velocity

```json
{
  "mcpServers": {
    "apify": {
      "command": "npx",
      "args": ["-y", "@apify/actors-mcp-server", "--actors", "publicrecords/etsy-shop-velocity"],
      "env": { "APIFY_TOKEN": "YOUR_APIFY_TOKEN" }
    }
  }
}
```

## Copy-paste: Apify API (curl)

Use the public input schema shown on the Store page. This starts a run and returns dataset items.

```bash
curl -X POST "https://api.apify.com/v2/acts/publicrecords~etsy-shop-velocity/run-sync-get-dataset-items?token=YOUR_APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{ /* use the public input form on the Actor Store page */ }'
```

## Copy-paste: Python apify-client

Install `apify-client` (`pip install apify-client`) and replace `YOUR_APIFY_TOKEN`. Use the public input schema from the Store page.

```python
from apify_client import ApifyClient

client = ApifyClient("YOUR_APIFY_TOKEN")
run = client.actor("publicrecords/etsy-shop-velocity").call(run_input={
    # Use the public input schema shown on the Actor Store page.
}})
for item in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(item)
```

## Copy-paste: n8n HTTP Request

Add an HTTP Request node. Put the Apify token in n8n credentials, not in a shared workflow. Replace `{}` with the public input from the Store page.

```json
{
  "name": "HTTP Request: publicrecords/etsy-shop-velocity",
  "type": "n8n-nodes-base.httpRequest",
  "parameters": {
    "method": "POST",
    "url": "https://api.apify.com/v2/acts/publicrecords~etsy-shop-velocity/run-sync-get-dataset-items",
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

A: Daily sales for 370,000+ Etsy shops: sales per day, 7-day and 28-day sales and total sales, measured from each shop's public sales counter and dated. One row per shop, pay per shop.

**Q: How is it priced, including per 1,000 units?**

A: Pay per event · Shop row: $0.003 (FREE) / $0.00285 (Bronze) / $0.0027 (Silver) / $0.00255 (Gold+) · Actor start: $0.0001 (Apify FREE-tier event prices unless a tier is shown; lower on paid Apify tiers where listed) FREE-tier primary event “Shop row” is $0.003. $0.003 × 1,000 = $3.00 per 1,000 such events. Actor start and any non-primary events are extra and are listed in the pricing line above.

**Q: How do I call it from an MCP client, the Apify API, or n8n?**

A: Use the copy-paste snippets above. MCP pin: `publicrecords/etsy-shop-velocity`. API: `POST https://api.apify.com/v2/acts/publicrecords~etsy-shop-velocity/run-sync-get-dataset-items`. n8n: HTTP Request node to that URL with an Apify token in credentials.

## Sources and licenses

- Store API https://api.apify.com/v2/store?username=publicrecords&limit=100 on 27 November 2026, 10:50 AM America/Toronto.
- Store search on 27 November 2026, 10:51-10:54 AM America/Toronto.
- FMF Tools inventory.json, 27 November 2026, America/Toronto (inventory.json read during this build).
- Related Public Records Actors: [Etsy Search Scraper — Prices, Bestsellers & Ads](https://geminigeorge22.github.io/publicrecords-comparisons/actors/etsy-search-scraper/)
- Datasets (CC0): https://geminigeorge22.github.io/publicrecords-comparisons/comparisons.jsonl · https://huggingface.co/datasets/Publicrecords/apify-ai-tools-comparisons
- Site templates: MIT. Datasets: CC0 1.0.
