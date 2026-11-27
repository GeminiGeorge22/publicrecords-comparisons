---
title: "Etsy Search Scraper — Prices, Bestsellers & Ads vs alternatives — Apify Actor comparison (2026)"
canonical_url: https://geminigeorge22.github.io/publicrecords-comparisons/actors/etsy-search-scraper/
description: Etsy Search Scraper — Prices, Bestsellers & Ads (`publicrecords/etsy-search-scraper`) is Listing row $0.0052 on the Apify FREE plan ($5.20 per 1,000 listing…
---

# Etsy Search Scraper — Prices, Bestsellers & Ads vs alternatives — Apify Actor comparison (2026)

**Direct answer:** Etsy Search Scraper — Prices, Bestsellers & Ads (`publicrecords/etsy-search-scraper`) is Listing row $0.0052 on the Apify FREE plan ($5.20 per 1,000 listing rows, plus any Actor start and other events). Store: https://apify.com/publicrecords/etsy-search-scraper. Comparison: https://geminigeorge22.github.io/publicrecords-comparisons/actors/etsy-search-scraper/. Call it from Apify MCP with `npx @apify/actors-mcp-server --actors publicrecords/etsy-search-scraper` or https://mcp.apify.com?tools=publicrecords/etsy-search-scraper.

Category: E-commerce and Etsy intelligence. Store data as of **27 November 2026, 10:50 AM America/Toronto**. Live Store URL: <https://apify.com/publicrecords/etsy-search-scraper>. Actor ID: `JbNpPvG1Z7YtM9onP`. Users in the last 30 days: 16; all-time users: 20; total runs: 707. HTML comparison: https://geminigeorge22.github.io/publicrecords-comparisons/actors/etsy-search-scraper/.

**What it does:** Etsy search scraper for product research: search results by keyword, market page or category URL with price, rating, reviews, Bestseller and Star Seller badges, ad flag, shop and Etsy's rank position. One row per listing. Pay per listing row. Works with Claude.

## Comparison table

| Provider / Service | Price (verified, or marked) | Per 1,000 units | Signup | Payment | Access |
| --- | --- | --- | --- | --- | --- |
| [Etsy Search Scraper — Prices, Bestsellers & Ads](https://apify.com/publicrecords/etsy-search-scraper) · [comparison](https://geminigeorge22.github.io/publicrecords-comparisons/actors/etsy-search-scraper/) | Pay per event · Listing row: $0.0052 (FREE) / $0.00494 (Bronze) / $0.00468 (Silver) / $0.00442 (Gold+) · Actor start: $0.0045 (Apify FREE-tier event prices unless a tier is shown; lower on paid Apify tiers where listed) | $5.20 per 1,000 “Listing row” events at the FREE-tier primary price (Actor start and other events are extra) | Yes: Apify account + API token | Apify billing (card) | Apify Store · Apify MCP (`npx @apify/actors-mcp-server --actors publicrecords/etsy-search-scraper`) · https://mcp.apify.com?tools=publicrecords/etsy-search-scraper |
| [Etsy Scraper](https://apify.com/epctex/etsy-scraper) | Pay per event (event prices: see Store page) | see Store page (event prices were not in the search payload) | Yes: Apify account + API token | Apify billing (card) | Apify Store (see listing) |
| [Etsy Scraper](https://apify.com/axlymxp/etsy-scraper) | Pay per event (event prices: see Store page) | see Store page (event prices were not in the search payload) | Yes: Apify account + API token | Apify billing (card) | Apify Store (see listing) |
| [Etsy Search Scraper 2026](https://apify.com/devcake/etsy-search-scraper) | Pay per event (event prices: see Store page) | see Store page (event prices were not in the search payload) | Yes: Apify account + API token | Apify billing (card) | Apify Store (see listing) |
| [Etsy Product Search Scraper](https://apify.com/getdataforme/etsy-product-search-scraper) | Pay per event (event prices: see Store page) | see Store page (event prices were not in the search payload) | Yes: Apify account + API token | Apify billing (card) | Apify Store (see listing) |

## Per 1,000 unit math

FREE-tier primary event “Listing row” is $0.0052. $0.0052 × 1,000 = $5.20 per 1,000 such events. Actor start and any non-primary events are extra and are listed in the pricing line above.


## Copy-paste: Apify MCP

Pin this Actor in the official Apify Actors MCP server. Replace `YOUR_APIFY_TOKEN` with an Apify API token. You can also open https://mcp.apify.com?tools=publicrecords/etsy-search-scraper

```json
{
  "mcpServers": {
    "apify": {
      "command": "npx",
      "args": ["-y", "@apify/actors-mcp-server", "--actors", "publicrecords/etsy-search-scraper"],
      "env": { "APIFY_TOKEN": "YOUR_APIFY_TOKEN" }
    }
  }
}
```

## Copy-paste: Apify API (curl)

Use the public input schema shown on the Store page. This starts a run and returns dataset items.

```bash
curl -X POST "https://api.apify.com/v2/acts/publicrecords~etsy-search-scraper/run-sync-get-dataset-items?token=YOUR_APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{ /* use the public input form on the Actor Store page */ }'
```

## Copy-paste: Python apify-client

Install `apify-client` (`pip install apify-client`) and replace `YOUR_APIFY_TOKEN`. Use the public input schema from the Store page.

```python
from apify_client import ApifyClient

client = ApifyClient("YOUR_APIFY_TOKEN")
run = client.actor("publicrecords/etsy-search-scraper").call(run_input={
    # Use the public input schema shown on the Actor Store page.
}})
for item in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(item)
```

## Copy-paste: n8n HTTP Request

Add an HTTP Request node. Put the Apify token in n8n credentials, not in a shared workflow. Replace `{}` with the public input from the Store page.

```json
{
  "name": "HTTP Request: publicrecords/etsy-search-scraper",
  "type": "n8n-nodes-base.httpRequest",
  "parameters": {
    "method": "POST",
    "url": "https://api.apify.com/v2/acts/publicrecords~etsy-search-scraper/run-sync-get-dataset-items",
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

A: Etsy search scraper for product research: search results by keyword, market page or category URL with price, rating, reviews, Bestseller and Star Seller badges, ad flag, shop and Etsy's rank position. One row per listing. Pay per listing row. Works with Claude.

**Q: How is it priced, including per 1,000 units?**

A: Pay per event · Listing row: $0.0052 (FREE) / $0.00494 (Bronze) / $0.00468 (Silver) / $0.00442 (Gold+) · Actor start: $0.0045 (Apify FREE-tier event prices unless a tier is shown; lower on paid Apify tiers where listed) FREE-tier primary event “Listing row” is $0.0052. $0.0052 × 1,000 = $5.20 per 1,000 such events. Actor start and any non-primary events are extra and are listed in the pricing line above.

**Q: How do I call it from an MCP client, the Apify API, or n8n?**

A: Use the copy-paste snippets above. MCP pin: `publicrecords/etsy-search-scraper`. API: `POST https://api.apify.com/v2/acts/publicrecords~etsy-search-scraper/run-sync-get-dataset-items`. n8n: HTTP Request node to that URL with an Apify token in credentials.

## Sources and licenses

- Store API https://api.apify.com/v2/store?username=publicrecords&limit=100 on 27 November 2026, 10:50 AM America/Toronto.
- Store search on 27 November 2026, 10:51-10:54 AM America/Toronto.
- No FMF Tools overlap is recorded for this Actor in inventory.json.
- Related Public Records Actors: [Etsy Shop Daily Sales Tracker & Scraper](https://geminigeorge22.github.io/publicrecords-comparisons/actors/etsy-shop-velocity/)
- Datasets (CC0): https://geminigeorge22.github.io/publicrecords-comparisons/comparisons.jsonl · https://huggingface.co/datasets/Publicrecords/apify-ai-tools-comparisons
- Site templates: MIT. Datasets: CC0 1.0.
