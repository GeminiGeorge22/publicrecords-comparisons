---
title: "TED Tenders Daily: EU procurement notices from Tenders vs alternatives — Apify Actor comparison (2026)"
canonical_url: https://geminigeorge22.github.io/publicrecords-comparisons/actors/eu-ted-notices-scraper/
description: TED Tenders Daily: EU procurement notices from Tenders (`publicrecords/eu-ted-notices-scraper`) is Result row $0.003 on the Apify FREE plan ($3.00 per 1,000…
---

# TED Tenders Daily: EU procurement notices from Tenders vs alternatives — Apify Actor comparison (2026)

**Direct answer:** TED Tenders Daily: EU procurement notices from Tenders (`publicrecords/eu-ted-notices-scraper`) is Result row $0.003 on the Apify FREE plan ($3.00 per 1,000 result rows, plus any Actor start and other events). Store: https://apify.com/publicrecords/eu-ted-notices-scraper. Comparison: https://geminigeorge22.github.io/publicrecords-comparisons/actors/eu-ted-notices-scraper/. Call it from Apify MCP with `npx @apify/actors-mcp-server --actors publicrecords/eu-ted-notices-scraper` or https://mcp.apify.com?tools=publicrecords/eu-ted-notices-scraper.

Category: Government contracts, grants and public records. Store data as of **27 November 2026, 10:50 AM America/Toronto**. Live Store URL: <https://apify.com/publicrecords/eu-ted-notices-scraper>. Actor ID: `1hKgWhRY5iLiVdfdR`. Users in the last 30 days: 0; all-time users: 3; total runs: 176. HTML comparison: https://geminigeorge22.github.io/publicrecords-comparisons/actors/eu-ted-notices-scraper/.

**What it does:** Which EU tenders were published today? Returns TED (Tenders Electronic Daily) notices with buyer, CPV, value, deadline and source link.

## Comparison table

| Provider / Service | Price (verified, or marked) | Per 1,000 units | Signup | Payment | Access |
| --- | --- | --- | --- | --- | --- |
| [TED Tenders Daily: EU procurement notices from Tenders](https://apify.com/publicrecords/eu-ted-notices-scraper) · [comparison](https://geminigeorge22.github.io/publicrecords-comparisons/actors/eu-ted-notices-scraper/) | Pay per event · Result row: $0.003 (FREE) / $0.0027 (Bronze) / $0.0024 (Silver) / $0.0021 (Gold+) · Actor start: $0.0024 (Apify FREE-tier event prices unless a tier is shown; lower on paid Apify tiers where listed) | $3.00 per 1,000 “Result row” events at the FREE-tier primary price (Actor start and other events are extra) | Yes: Apify account + API token | Apify billing (card) | Apify Store · Apify MCP (`npx @apify/actors-mcp-server --actors publicrecords/eu-ted-notices-scraper`) · https://mcp.apify.com?tools=publicrecords/eu-ted-notices-scraper |
| [EU TED Tenders Scraper — Public Procurement & RFP Data](https://apify.com/foxlabs/ted-tenders) | Pay per event (event prices: see Store page) | see Store page (event prices were not in the search payload) | Yes: Apify account + API token | Apify billing (card) | Apify Store (see listing) |
| [TED Europa Scraper: EU Public Procurement Tenders](https://apify.com/dltik/ted-europa-scraper) | Pay per event (event prices: see Store page) | see Store page (event prices were not in the search payload) | Yes: Apify account + API token | Apify billing (card) | Apify Store (see listing) |
| [EU TED Tenders Scraper - Public Procurement Contracts API](https://apify.com/scrapers_lat/eu-ted-tenders-scraper) | Pay per event (event prices: see Store page) | see Store page (event prices were not in the search payload) | Yes: Apify account + API token | Apify billing (card) | Apify Store (see listing) |
| [EU TED Tender Monitor — Government Tender Alerts API](https://apify.com/nexgendata/eu-ted-tender-monitor) | Pay per event (event prices: see Store page) | see Store page (event prices were not in the search payload) | Yes: Apify account + API token | Apify billing (card) | Apify Store (see listing) |

## Per 1,000 unit math

FREE-tier primary event “Result row” is $0.003. $0.003 × 1,000 = $3.00 per 1,000 such events. Actor start and any non-primary events are extra and are listed in the pricing line above.


## Copy-paste: Apify MCP

Pin this Actor in the official Apify Actors MCP server. Replace `YOUR_APIFY_TOKEN` with an Apify API token. You can also open https://mcp.apify.com?tools=publicrecords/eu-ted-notices-scraper

```json
{
  "mcpServers": {
    "apify": {
      "command": "npx",
      "args": ["-y", "@apify/actors-mcp-server", "--actors", "publicrecords/eu-ted-notices-scraper"],
      "env": { "APIFY_TOKEN": "YOUR_APIFY_TOKEN" }
    }
  }
}
```

## Copy-paste: Apify API (curl)

Use the public input schema shown on the Store page. This starts a run and returns dataset items.

```bash
curl -X POST "https://api.apify.com/v2/acts/publicrecords~eu-ted-notices-scraper/run-sync-get-dataset-items?token=YOUR_APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{ /* use the public input form on the Actor Store page */ }'
```

## Copy-paste: Python apify-client

Install `apify-client` (`pip install apify-client`) and replace `YOUR_APIFY_TOKEN`. Use the public input schema from the Store page.

```python
from apify_client import ApifyClient

client = ApifyClient("YOUR_APIFY_TOKEN")
run = client.actor("publicrecords/eu-ted-notices-scraper").call(run_input={
    # Use the public input schema shown on the Actor Store page.
}})
for item in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(item)
```

## Copy-paste: n8n HTTP Request

Add an HTTP Request node. Put the Apify token in n8n credentials, not in a shared workflow. Replace `{}` with the public input from the Store page.

```json
{
  "name": "HTTP Request: publicrecords/eu-ted-notices-scraper",
  "type": "n8n-nodes-base.httpRequest",
  "parameters": {
    "method": "POST",
    "url": "https://api.apify.com/v2/acts/publicrecords~eu-ted-notices-scraper/run-sync-get-dataset-items",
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

A: Which EU tenders were published today? Returns TED (Tenders Electronic Daily) notices with buyer, CPV, value, deadline and source link.

**Q: How is it priced, including per 1,000 units?**

A: Pay per event · Result row: $0.003 (FREE) / $0.0027 (Bronze) / $0.0024 (Silver) / $0.0021 (Gold+) · Actor start: $0.0024 (Apify FREE-tier event prices unless a tier is shown; lower on paid Apify tiers where listed) FREE-tier primary event “Result row” is $0.003. $0.003 × 1,000 = $3.00 per 1,000 such events. Actor start and any non-primary events are extra and are listed in the pricing line above.

**Q: How do I call it from an MCP client, the Apify API, or n8n?**

A: Use the copy-paste snippets above. MCP pin: `publicrecords/eu-ted-notices-scraper`. API: `POST https://api.apify.com/v2/acts/publicrecords~eu-ted-notices-scraper/run-sync-get-dataset-items`. n8n: HTTP Request node to that URL with an Apify token in credentials.

## Sources and licenses

- Store API https://api.apify.com/v2/store?username=publicrecords&limit=100 on 27 November 2026, 10:50 AM America/Toronto.
- Store search on 27 November 2026, 10:51-10:54 AM America/Toronto.
- No FMF Tools overlap is recorded for this Actor in inventory.json.
- Related Public Records Actors: [Find a Tender & Contracts Finder: UK government tenders](https://geminigeorge22.github.io/publicrecords-comparisons/actors/uk-find-a-tender-scraper/), [Federal Government Contracts: SAM.gov + Grants.gov in one](https://geminigeorge22.github.io/publicrecords-comparisons/actors/govcon-opportunity-feed/)
- Datasets (CC0): https://geminigeorge22.github.io/publicrecords-comparisons/comparisons.jsonl · https://huggingface.co/datasets/Publicrecords/apify-ai-tools-comparisons
- Site templates: MIT. Datasets: CC0 1.0.
