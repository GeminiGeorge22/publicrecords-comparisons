---
title: "Grants.gov Search API: federal grants list with deadlines vs alternatives — Apify Actor comparison (2026)"
canonical_url: https://geminigeorge22.github.io/publicrecords-comparisons/actors/grants-gov-scraper/
description: Grants.gov Search API: federal grants list with deadlines (`publicrecords/grants-gov-scraper`) is Result row $0.004 on the Apify FREE plan ($4.00 per 1,000…
---

# Grants.gov Search API: federal grants list with deadlines vs alternatives — Apify Actor comparison (2026)

**Direct answer:** Grants.gov Search API: federal grants list with deadlines (`publicrecords/grants-gov-scraper`) is Result row $0.004 on the Apify FREE plan ($4.00 per 1,000 result rows, plus any Actor start and other events). Store: https://apify.com/publicrecords/grants-gov-scraper. Comparison: https://geminigeorge22.github.io/publicrecords-comparisons/actors/grants-gov-scraper/. Call it from Apify MCP with `npx @apify/actors-mcp-server --actors publicrecords/grants-gov-scraper` or https://mcp.apify.com?tools=publicrecords/grants-gov-scraper.

Category: Government contracts, grants and public records. Store data as of **27 November 2026, 10:50 AM America/Toronto**. Live Store URL: <https://apify.com/publicrecords/grants-gov-scraper>. Actor ID: `gt17rxLQFknDcdFIN`. Users in the last 30 days: 0; all-time users: 2; total runs: 174. HTML comparison: https://geminigeorge22.github.io/publicrecords-comparisons/actors/grants-gov-scraper/.

**What it does:** Which federal grants are open right now? Searches Grants.gov and returns opportunity, agency, deadline, eligibility and the source link.

## Comparison table

| Provider / Service | Price (verified, or marked) | Per 1,000 units | Signup | Payment | Access |
| --- | --- | --- | --- | --- | --- |
| [Grants.gov Search API: federal grants list with deadlines](https://apify.com/publicrecords/grants-gov-scraper) · [comparison](https://geminigeorge22.github.io/publicrecords-comparisons/actors/grants-gov-scraper/) | Pay per event · Result row: $0.004 (FREE) / $0.0036 (Bronze) / $0.0032 (Silver) / $0.0028 (Gold+) · Actor start: $0.0021 (Apify FREE-tier event prices unless a tier is shown; lower on paid Apify tiers where listed) | $4.00 per 1,000 “Result row” events at the FREE-tier primary price (Actor start and other events are extra) | Yes: Apify account + API token | Apify billing (card) | Apify Store · Apify MCP (`npx @apify/actors-mcp-server --actors publicrecords/grants-gov-scraper`) · https://mcp.apify.com?tools=publicrecords/grants-gov-scraper |
| [Federal Grants Database \| Grants.gov Data \| $1.5 / 1K](https://apify.com/hridayrungta/grants-gov-scraper) | Pay per event (event prices: see Store page) | see Store page (event prices were not in the search payload) | Yes: Apify account + API token | Apify billing (card) | Apify Store (see listing) |
| [Grants.gov Federal Grants Scraper](https://apify.com/solidcode/grants-gov-scraper) | Pay per event (event prices: see Store page) | see Store page (event prices were not in the search payload) | Yes: Apify account + API token | Apify billing (card) | Apify Store (see listing) |
| [Grants.gov API - Federal Grant Opportunities](https://apify.com/alizarin_refrigerator-owner/grants-gov-api---federal-grant-opportunities) | Pay per event (event prices: see Store page) | see Store page (event prices were not in the search payload) | Yes: Apify account + API token | Apify billing (card) | Apify Store (see listing) |
| [Grants.gov Opportunity Scraper](https://apify.com/moving_beacon-owner1/grants-gov-opportunity-scraper) | Pay per event (event prices: see Store page) | see Store page (event prices were not in the search payload) | Yes: Apify account + API token | Apify billing (card) | Apify Store (see listing) |

## Per 1,000 unit math

FREE-tier primary event “Result row” is $0.004. $0.004 × 1,000 = $4.00 per 1,000 such events. Actor start and any non-primary events are extra and are listed in the pricing line above.


## Copy-paste: Apify MCP

Pin this Actor in the official Apify Actors MCP server. Replace `YOUR_APIFY_TOKEN` with an Apify API token. You can also open https://mcp.apify.com?tools=publicrecords/grants-gov-scraper

```json
{
  "mcpServers": {
    "apify": {
      "command": "npx",
      "args": ["-y", "@apify/actors-mcp-server", "--actors", "publicrecords/grants-gov-scraper"],
      "env": { "APIFY_TOKEN": "YOUR_APIFY_TOKEN" }
    }
  }
}
```

## Copy-paste: Apify API (curl)

Use the public input schema shown on the Store page. This starts a run and returns dataset items.

```bash
curl -X POST "https://api.apify.com/v2/acts/publicrecords~grants-gov-scraper/run-sync-get-dataset-items?token=YOUR_APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{ /* use the public input form on the Actor Store page */ }'
```

## Copy-paste: Python apify-client

Install `apify-client` (`pip install apify-client`) and replace `YOUR_APIFY_TOKEN`. Use the public input schema from the Store page.

```python
from apify_client import ApifyClient

client = ApifyClient("YOUR_APIFY_TOKEN")
run = client.actor("publicrecords/grants-gov-scraper").call(run_input={
    # Use the public input schema shown on the Actor Store page.
}})
for item in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(item)
```

## Copy-paste: n8n HTTP Request

Add an HTTP Request node. Put the Apify token in n8n credentials, not in a shared workflow. Replace `{}` with the public input from the Store page.

```json
{
  "name": "HTTP Request: publicrecords/grants-gov-scraper",
  "type": "n8n-nodes-base.httpRequest",
  "parameters": {
    "method": "POST",
    "url": "https://api.apify.com/v2/acts/publicrecords~grants-gov-scraper/run-sync-get-dataset-items",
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

A: Which federal grants are open right now? Searches Grants.gov and returns opportunity, agency, deadline, eligibility and the source link.

**Q: How is it priced, including per 1,000 units?**

A: Pay per event · Result row: $0.004 (FREE) / $0.0036 (Bronze) / $0.0032 (Silver) / $0.0028 (Gold+) · Actor start: $0.0021 (Apify FREE-tier event prices unless a tier is shown; lower on paid Apify tiers where listed) FREE-tier primary event “Result row” is $0.004. $0.004 × 1,000 = $4.00 per 1,000 such events. Actor start and any non-primary events are extra and are listed in the pricing line above.

**Q: How do I call it from an MCP client, the Apify API, or n8n?**

A: Use the copy-paste snippets above. MCP pin: `publicrecords/grants-gov-scraper`. API: `POST https://api.apify.com/v2/acts/publicrecords~grants-gov-scraper/run-sync-get-dataset-items`. n8n: HTTP Request node to that URL with an Apify token in credentials.

## Sources and licenses

- Store API https://api.apify.com/v2/store?username=publicrecords&limit=100 on 27 November 2026, 10:50 AM America/Toronto.
- Store search on 27 November 2026, 10:51-10:54 AM America/Toronto.
- No FMF Tools overlap is recorded for this Actor in inventory.json.
- Related Public Records Actors: [Federal Government Contracts: SAM.gov + Grants.gov in one](https://geminigeorge22.github.io/publicrecords-comparisons/actors/govcon-opportunity-feed/), [USAspending API Awards: federal contract and grant awards](https://geminigeorge22.github.io/publicrecords-comparisons/actors/usaspending-awards-scraper/)
- Datasets (CC0): https://geminigeorge22.github.io/publicrecords-comparisons/comparisons.jsonl · https://huggingface.co/datasets/Publicrecords/apify-ai-tools-comparisons
- Site templates: MIT. Datasets: CC0 1.0.
