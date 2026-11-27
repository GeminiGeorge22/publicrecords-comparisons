---
title: "Lever Jobs Scraper & API: New Postings Since Any Date vs alternatives — Apify Actor comparison (2026)"
canonical_url: https://geminigeorge22.github.io/publicrecords-comparisons/actors/lever-jobs-scraper/
description: Lever Jobs Scraper & API: New Postings Since Any Date (`publicrecords/lever-jobs-scraper`) is Job posting returned $0.0009 on the Apify FREE plan ($0.90 per…
---

# Lever Jobs Scraper & API: New Postings Since Any Date vs alternatives — Apify Actor comparison (2026)

**Direct answer:** Lever Jobs Scraper & API: New Postings Since Any Date (`publicrecords/lever-jobs-scraper`) is Job posting returned $0.0009 on the Apify FREE plan ($0.90 per 1,000 job posting returneds, plus any Actor start and other events). Store: https://apify.com/publicrecords/lever-jobs-scraper. Comparison: https://geminigeorge22.github.io/publicrecords-comparisons/actors/lever-jobs-scraper/. Call it from Apify MCP with `npx @apify/actors-mcp-server --actors publicrecords/lever-jobs-scraper` or https://mcp.apify.com?tools=publicrecords/lever-jobs-scraper.

Category: ATS and job-board data. Store data as of **27 November 2026, 10:50 AM America/Toronto**. Live Store URL: <https://apify.com/publicrecords/lever-jobs-scraper>. Actor ID: `uwCjpEmn3ocV8r9aZ`. Users in the last 30 days: 1; all-time users: 2; total runs: 85. HTML comparison: https://geminigeorge22.github.io/publicrecords-comparisons/actors/lever-jobs-scraper/.

**What it does:** Lever jobs scraper: scrape Lever jobs and job postings from any Lever job board, only those created since a date or window (24h, 7d, 30d). Title, location, team, workplace type, URL, description. Pay per result.

## Comparison table

| Provider / Service | Price (verified, or marked) | Per 1,000 units | Signup | Payment | Access |
| --- | --- | --- | --- | --- | --- |
| [Lever Jobs Scraper & API: New Postings Since Any Date](https://apify.com/publicrecords/lever-jobs-scraper) · [comparison](https://geminigeorge22.github.io/publicrecords-comparisons/actors/lever-jobs-scraper/) | Pay per event · Job posting returned: $0.0009 (FREE) / $0.000855 (Bronze) / $0.00081 (Silver) / $0.000765 (Gold+) · Actor start: $0.0018 (Apify FREE-tier event prices unless a tier is shown; lower on paid Apify tiers where listed) | $0.90 per 1,000 “Job posting returned” events at the FREE-tier primary price (Actor start and other events are extra) | Yes: Apify account + API token | Apify billing (card) | Apify Store · Apify MCP (`npx @apify/actors-mcp-server --actors publicrecords/lever-jobs-scraper`) · https://mcp.apify.com?tools=publicrecords/lever-jobs-scraper |
| [Lever Jobs Scraper & API](https://apify.com/jobo.world/lever-jobs-scraper-api) | Pay per event (event prices: see Store page) | see Store page (event prices were not in the search payload) | Yes: Apify account + API token | Apify billing (card) | Apify Store (see listing) |
| [Lever Jobs Scraper - Tech Company Careers](https://apify.com/benthepythondev/lever-jobs-scraper) | Pay per event (event prices: see Store page) | see Store page (event prices were not in the search payload) | Yes: Apify account + API token | Apify billing (card) | Apify Store (see listing) |
| [Lever Jobs Scraper & API — Job Boards, Remote Jobs, Salaries](https://apify.com/lergassy/lever-jobs-scraper) | Pay per event (event prices: see Store page) | see Store page (event prices were not in the search payload) | Yes: Apify account + API token | Apify billing (card) | Apify Store (see listing) |
| [Lever Jobs Scraper & API [$0.99💰] Filters · Auto-Translate](https://apify.com/memo23/lever-jobs-scraper) | Pay per event (event prices: see Store page) | see Store page (event prices were not in the search payload) | Yes: Apify account + API token | Apify billing (card) | Apify Store (see listing) |

## Per 1,000 unit math

FREE-tier primary event “Job posting returned” is $0.0009. $0.0009 × 1,000 = $0.90 per 1,000 such events. Actor start and any non-primary events are extra and are listed in the pricing line above.


## Copy-paste: Apify MCP

Pin this Actor in the official Apify Actors MCP server. Replace `YOUR_APIFY_TOKEN` with an Apify API token. You can also open https://mcp.apify.com?tools=publicrecords/lever-jobs-scraper

```json
{
  "mcpServers": {
    "apify": {
      "command": "npx",
      "args": ["-y", "@apify/actors-mcp-server", "--actors", "publicrecords/lever-jobs-scraper"],
      "env": { "APIFY_TOKEN": "YOUR_APIFY_TOKEN" }
    }
  }
}
```

## Copy-paste: Apify API (curl)

Use the public input schema shown on the Store page. This starts a run and returns dataset items.

```bash
curl -X POST "https://api.apify.com/v2/acts/publicrecords~lever-jobs-scraper/run-sync-get-dataset-items?token=YOUR_APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{ /* use the public input form on the Actor Store page */ }'
```

## Copy-paste: Python apify-client

Install `apify-client` (`pip install apify-client`) and replace `YOUR_APIFY_TOKEN`. Use the public input schema from the Store page.

```python
from apify_client import ApifyClient

client = ApifyClient("YOUR_APIFY_TOKEN")
run = client.actor("publicrecords/lever-jobs-scraper").call(run_input={
    # Use the public input schema shown on the Actor Store page.
}})
for item in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(item)
```

## Copy-paste: n8n HTTP Request

Add an HTTP Request node. Put the Apify token in n8n credentials, not in a shared workflow. Replace `{}` with the public input from the Store page.

```json
{
  "name": "HTTP Request: publicrecords/lever-jobs-scraper",
  "type": "n8n-nodes-base.httpRequest",
  "parameters": {
    "method": "POST",
    "url": "https://api.apify.com/v2/acts/publicrecords~lever-jobs-scraper/run-sync-get-dataset-items",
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

## Live n8n workflow JSON

Import these ready-made n8n workflow files from the `GeminiGeorge22/publicrecords-mcp` repository. Store the Apify token in n8n credentials; do not paste tokens into the workflow file.

- [ats-jobs-airtable-n8n.json](https://raw.githubusercontent.com/GeminiGeorge22/publicrecords-mcp/main/examples/n8n/ats-jobs-airtable-n8n.json)

## FAQ

**Q: What does this Actor do?**

A: Lever jobs scraper: scrape Lever jobs and job postings from any Lever job board, only those created since a date or window (24h, 7d, 30d). Title, location, team, workplace type, URL, description. Pay per result.

**Q: How is it priced, including per 1,000 units?**

A: Pay per event · Job posting returned: $0.0009 (FREE) / $0.000855 (Bronze) / $0.00081 (Silver) / $0.000765 (Gold+) · Actor start: $0.0018 (Apify FREE-tier event prices unless a tier is shown; lower on paid Apify tiers where listed) FREE-tier primary event “Job posting returned” is $0.0009. $0.0009 × 1,000 = $0.90 per 1,000 such events. Actor start and any non-primary events are extra and are listed in the pricing line above.

**Q: How do I call it from an MCP client, the Apify API, or n8n?**

A: Use the copy-paste snippets above. MCP pin: `publicrecords/lever-jobs-scraper`. API: `POST https://api.apify.com/v2/acts/publicrecords~lever-jobs-scraper/run-sync-get-dataset-items`. n8n: HTTP Request node to that URL with an Apify token in credentials.

## Sources and licenses

- Store API https://api.apify.com/v2/store?username=publicrecords&limit=100 on 27 November 2026, 10:50 AM America/Toronto.
- Store search on 27 November 2026, 10:51-10:54 AM America/Toronto.
- No FMF Tools overlap is recorded for this Actor in inventory.json.
- Related Public Records Actors: [Ashby Jobs Scraper — New Job Postings Since Any Date](https://geminigeorge22.github.io/publicrecords-comparisons/actors/ashby-jobs-scraper/), [Greenhouse Jobs Scraper & API: New Postings Since Any Date](https://geminigeorge22.github.io/publicrecords-comparisons/actors/greenhouse-jobs-scraper/), [SmartRecruiters Jobs Scraper — New Postings Since Any Date](https://geminigeorge22.github.io/publicrecords-comparisons/actors/smartrecruiters-jobs-scraper/)
- Datasets (CC0): https://geminigeorge22.github.io/publicrecords-comparisons/comparisons.jsonl · https://huggingface.co/datasets/Publicrecords/apify-ai-tools-comparisons
- Site templates: MIT. Datasets: CC0 1.0.
