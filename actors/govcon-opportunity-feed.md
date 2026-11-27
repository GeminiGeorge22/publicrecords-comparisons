---
title: "Federal Government Contracts: SAM.gov + Grants.gov in one vs alternatives — Apify Actor comparison (2026)"
canonical_url: https://geminigeorge22.github.io/publicrecords-comparisons/actors/govcon-opportunity-feed/
description: Federal Government Contracts: SAM.gov + Grants.gov in one (`publicrecords/govcon-opportunity-feed`) is Opportunity record $0.002 on the Apify FREE plan…
---

# Federal Government Contracts: SAM.gov + Grants.gov in one vs alternatives — Apify Actor comparison (2026)

**Direct answer:** Federal Government Contracts: SAM.gov + Grants.gov in one (`publicrecords/govcon-opportunity-feed`) is Opportunity record $0.002 on the Apify FREE plan ($2.00 per 1,000 opportunity records, plus any Actor start and other events). Store: https://apify.com/publicrecords/govcon-opportunity-feed. Comparison: https://geminigeorge22.github.io/publicrecords-comparisons/actors/govcon-opportunity-feed/. Call it from Apify MCP with `npx @apify/actors-mcp-server --actors publicrecords/govcon-opportunity-feed` or https://mcp.apify.com?tools=publicrecords/govcon-opportunity-feed.

Category: Government contracts, grants and public records. Store data as of **27 November 2026, 10:50 AM America/Toronto**. Live Store URL: <https://apify.com/publicrecords/govcon-opportunity-feed>. Actor ID: `lSCmJXC8EcsrtKezu`. Users in the last 30 days: 0; all-time users: 2; total runs: 291. HTML comparison: https://geminigeorge22.github.io/publicrecords-comparisons/actors/govcon-opportunity-feed/.

**What it does:** Which government contracts were posted today? Returns SAM.gov and Grants.gov notices in one feed, new-since-last-run deltas, and source links.

## Comparison table

| Provider / Service | Price (verified, or marked) | Per 1,000 units | Signup | Payment | Access |
| --- | --- | --- | --- | --- | --- |
| [Federal Government Contracts: SAM.gov + Grants.gov in one](https://apify.com/publicrecords/govcon-opportunity-feed) · [comparison](https://geminigeorge22.github.io/publicrecords-comparisons/actors/govcon-opportunity-feed/) | Pay per event · Opportunity record: $0.002 (FREE) / $0.0018 (Bronze) / $0.0016 (Silver) / $0.0014 (Gold+) · Delta record: $0.02 · Incumbent record: $0.01 · Actor start: $0.0001 (Apify FREE-tier event prices unless a tier is shown; lower on paid Apify tiers where listed) | $2.00 per 1,000 “Opportunity record” events at the FREE-tier primary price (Actor start and other events are extra) | Yes: Apify account + API token | Apify billing (card) | Apify Store · Apify MCP (`npx @apify/actors-mcp-server --actors publicrecords/govcon-opportunity-feed`) · https://mcp.apify.com?tools=publicrecords/govcon-opportunity-feed |
| [SAM.gov Government Contracts Scraper](https://apify.com/automation-lab/samgov-government-contracts-scraper) | Pay per event (event prices: see Store page) | see Store page (event prices were not in the search payload) | Yes: Apify account + API token | Apify billing (card) | Apify Store (see listing) |
| [SAM.gov Scraper - Federal Contract Opportunities & Contacts](https://apify.com/scrapesage/sam-gov-scraper) | Pay per event (event prices: see Store page) | see Store page (event prices were not in the search payload) | Yes: Apify account + API token | Apify billing (card) | Apify Store (see listing) |
| [SAM.gov Contract Opportunities Scraper — Federal Contracts](https://apify.com/jungle_synthesizer/samgov-scraper) | Pay per event (event prices: see Store page) | see Store page (event prices were not in the search payload) | Yes: Apify account + API token | Apify billing (card) | Apify Store (see listing) |
| [Government Contract Watch Scraper](https://apify.com/parseforge/us-gov-contract-watch-scraper) | Pay per event (event prices: see Store page) | see Store page (event prices were not in the search payload) | Yes: Apify account + API token | Apify billing (card) | Apify Store (see listing) |

## Per 1,000 unit math

FREE-tier primary event “Opportunity record” is $0.002. $0.002 × 1,000 = $2.00 per 1,000 such events. Actor start and any non-primary events are extra and are listed in the pricing line above.


## Copy-paste: Apify MCP

Pin this Actor in the official Apify Actors MCP server. Replace `YOUR_APIFY_TOKEN` with an Apify API token. You can also open https://mcp.apify.com?tools=publicrecords/govcon-opportunity-feed

```json
{
  "mcpServers": {
    "apify": {
      "command": "npx",
      "args": ["-y", "@apify/actors-mcp-server", "--actors", "publicrecords/govcon-opportunity-feed"],
      "env": { "APIFY_TOKEN": "YOUR_APIFY_TOKEN" }
    }
  }
}
```

## Copy-paste: Apify API (curl)

Use the public input schema shown on the Store page. This starts a run and returns dataset items.

```bash
curl -X POST "https://api.apify.com/v2/acts/publicrecords~govcon-opportunity-feed/run-sync-get-dataset-items?token=YOUR_APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{ /* use the public input form on the Actor Store page */ }'
```

## Copy-paste: Python apify-client

Install `apify-client` (`pip install apify-client`) and replace `YOUR_APIFY_TOKEN`. Use the public input schema from the Store page.

```python
from apify_client import ApifyClient

client = ApifyClient("YOUR_APIFY_TOKEN")
run = client.actor("publicrecords/govcon-opportunity-feed").call(run_input={
    # Use the public input schema shown on the Actor Store page.
}})
for item in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(item)
```

## Copy-paste: n8n HTTP Request

Add an HTTP Request node. Put the Apify token in n8n credentials, not in a shared workflow. Replace `{}` with the public input from the Store page.

```json
{
  "name": "HTTP Request: publicrecords/govcon-opportunity-feed",
  "type": "n8n-nodes-base.httpRequest",
  "parameters": {
    "method": "POST",
    "url": "https://api.apify.com/v2/acts/publicrecords~govcon-opportunity-feed/run-sync-get-dataset-items",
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

A: Which government contracts were posted today? Returns SAM.gov and Grants.gov notices in one feed, new-since-last-run deltas, and source links.

**Q: How is it priced, including per 1,000 units?**

A: Pay per event · Opportunity record: $0.002 (FREE) / $0.0018 (Bronze) / $0.0016 (Silver) / $0.0014 (Gold+) · Delta record: $0.02 · Incumbent record: $0.01 · Actor start: $0.0001 (Apify FREE-tier event prices unless a tier is shown; lower on paid Apify tiers where listed) FREE-tier primary event “Opportunity record” is $0.002. $0.002 × 1,000 = $2.00 per 1,000 such events. Actor start and any non-primary events are extra and are listed in the pricing line above.

**Q: How do I call it from an MCP client, the Apify API, or n8n?**

A: Use the copy-paste snippets above. MCP pin: `publicrecords/govcon-opportunity-feed`. API: `POST https://api.apify.com/v2/acts/publicrecords~govcon-opportunity-feed/run-sync-get-dataset-items`. n8n: HTTP Request node to that URL with an Apify token in credentials.

## Sources and licenses

- Store API https://api.apify.com/v2/store?username=publicrecords&limit=100 on 27 November 2026, 10:50 AM America/Toronto.
- Store search on 27 November 2026, 10:51-10:54 AM America/Toronto.
- No FMF Tools overlap is recorded for this Actor in inventory.json.
- Related Public Records Actors: [Grants.gov Search API: federal grants list with deadlines](https://geminigeorge22.github.io/publicrecords-comparisons/actors/grants-gov-scraper/), [USAspending API Awards: federal contract and grant awards](https://geminigeorge22.github.io/publicrecords-comparisons/actors/usaspending-awards-scraper/)
- Datasets (CC0): https://geminigeorge22.github.io/publicrecords-comparisons/comparisons.jsonl · https://huggingface.co/datasets/Publicrecords/apify-ai-tools-comparisons
- Site templates: MIT. Datasets: CC0 1.0.
