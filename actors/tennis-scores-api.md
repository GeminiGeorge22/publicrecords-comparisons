---
title: "Tennis Scores API: ATP & WTA Live Scores, Results, Rankings vs alternatives — Apify Actor comparison (2026)"
canonical_url: https://geminigeorge22.github.io/publicrecords-comparisons/actors/tennis-scores-api/
description: Tennis Scores API: ATP & WTA Live Scores, Results, Rankings (`publicrecords/tennis-scores-api`) is Match or ranking row $0.002 on the Apify FREE plan ($2.00…
---

# Tennis Scores API: ATP & WTA Live Scores, Results, Rankings vs alternatives — Apify Actor comparison (2026)

**Direct answer:** Tennis Scores API: ATP & WTA Live Scores, Results, Rankings (`publicrecords/tennis-scores-api`) is Match or ranking row $0.002 on the Apify FREE plan ($2.00 per 1,000 match or ranking rows, plus any Actor start and other events). Store: https://apify.com/publicrecords/tennis-scores-api. Comparison: https://geminigeorge22.github.io/publicrecords-comparisons/actors/tennis-scores-api/. Call it from Apify MCP with `npx @apify/actors-mcp-server --actors publicrecords/tennis-scores-api` or https://mcp.apify.com?tools=publicrecords/tennis-scores-api.

Category: Academic, knowledge, media and odds. Store data as of **27 November 2026, 10:50 AM America/Toronto**. Live Store URL: <https://apify.com/publicrecords/tennis-scores-api>. Actor ID: `ghSVRixW6z8K3Htcj`. Users in the last 30 days: 1; all-time users: 2; total runs: 2. HTML comparison: https://geminigeorge22.github.io/publicrecords-comparisons/actors/tennis-scores-api/.

**What it does:** Every ATP and WTA match for a date or a whole tournament (Grand Slams, singles, doubles, mixed): set-by-set scores, tiebreaks, seeds, round, court and winner, plus ATP/WTA rankings. No login, no proxy.

## Comparison table

| Provider / Service | Price (verified, or marked) | Per 1,000 units | Signup | Payment | Access |
| --- | --- | --- | --- | --- | --- |
| [Tennis Scores API: ATP & WTA Live Scores, Results, Rankings](https://apify.com/publicrecords/tennis-scores-api) · [comparison](https://geminigeorge22.github.io/publicrecords-comparisons/actors/tennis-scores-api/) | Pay per event · Match or ranking row: $0.002 · Actor start: $0.00005 (Apify FREE-tier event prices unless a tier is shown; lower on paid Apify tiers where listed) | $2.00 per 1,000 “Match or ranking row” events at the FREE-tier primary price (Actor start and other events are extra) | Yes: Apify account + API token | Apify billing (card) | Apify Store · Apify MCP (`npx @apify/actors-mcp-server --actors publicrecords/tennis-scores-api`) · https://mcp.apify.com?tools=publicrecords/tennis-scores-api |
| [Tennis Live Scores Scraper: ATP, WTA, Sets, Stats and Rankings](https://apify.com/getascraper/tennis-live-scores-scraper) | Pay per event (event prices: see Store page) | see Store page (event prices were not in the search payload) | Yes: Apify account + API token | Apify billing (card) | Apify Store (see listing) |
| [Flashscore Tennis Matches](https://apify.com/extractify-labs/flashscore-tennis-matches) | Pay per event (event prices: see Store page) | see Store page (event prices were not in the search payload) | Yes: Apify account + API token | Apify billing (card) | Apify Store (see listing) |
| [Tennis Scraper & API — ATP, WTA Stats, Point-by-Point, Odds](https://apify.com/incognito_mode/sofascore-tennis-scraper) | Pay per event (event prices: see Store page) | see Store page (event prices were not in the search payload) | Yes: Apify account + API token | Apify billing (card) | Apify Store (see listing) |
| [Tennis Scraper - Results, Schedule & Betting Odds (ATP, WTA)](https://apify.com/poetsc/tennis-results) | Pay per event (event prices: see Store page) | see Store page (event prices were not in the search payload) | Yes: Apify account + API token | Apify billing (card) | Apify Store (see listing) |

## Per 1,000 unit math

FREE-tier primary event “Match or ranking row” is $0.002. $0.002 × 1,000 = $2.00 per 1,000 such events. Actor start and any non-primary events are extra and are listed in the pricing line above.


## Copy-paste: Apify MCP

Pin this Actor in the official Apify Actors MCP server. Replace `YOUR_APIFY_TOKEN` with an Apify API token. You can also open https://mcp.apify.com?tools=publicrecords/tennis-scores-api

```json
{
  "mcpServers": {
    "apify": {
      "command": "npx",
      "args": ["-y", "@apify/actors-mcp-server", "--actors", "publicrecords/tennis-scores-api"],
      "env": { "APIFY_TOKEN": "YOUR_APIFY_TOKEN" }
    }
  }
}
```

## Copy-paste: Apify API (curl)

Use the public input schema shown on the Store page. This starts a run and returns dataset items.

```bash
curl -X POST "https://api.apify.com/v2/acts/publicrecords~tennis-scores-api/run-sync-get-dataset-items?token=YOUR_APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{ /* use the public input form on the Actor Store page */ }'
```

## Copy-paste: Python apify-client

Install `apify-client` (`pip install apify-client`) and replace `YOUR_APIFY_TOKEN`. Use the public input schema from the Store page.

```python
from apify_client import ApifyClient

client = ApifyClient("YOUR_APIFY_TOKEN")
run = client.actor("publicrecords/tennis-scores-api").call(run_input={
    # Use the public input schema shown on the Actor Store page.
}})
for item in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(item)
```

## Copy-paste: n8n HTTP Request

Add an HTTP Request node. Put the Apify token in n8n credentials, not in a shared workflow. Replace `{}` with the public input from the Store page.

```json
{
  "name": "HTTP Request: publicrecords/tennis-scores-api",
  "type": "n8n-nodes-base.httpRequest",
  "parameters": {
    "method": "POST",
    "url": "https://api.apify.com/v2/acts/publicrecords~tennis-scores-api/run-sync-get-dataset-items",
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

A: Every ATP and WTA match for a date or a whole tournament (Grand Slams, singles, doubles, mixed): set-by-set scores, tiebreaks, seeds, round, court and winner, plus ATP/WTA rankings. No login, no proxy.

**Q: How is it priced, including per 1,000 units?**

A: Pay per event · Match or ranking row: $0.002 · Actor start: $0.00005 (Apify FREE-tier event prices unless a tier is shown; lower on paid Apify tiers where listed) FREE-tier primary event “Match or ranking row” is $0.002. $0.002 × 1,000 = $2.00 per 1,000 such events. Actor start and any non-primary events are extra and are listed in the pricing line above.

**Q: How do I call it from an MCP client, the Apify API, or n8n?**

A: Use the copy-paste snippets above. MCP pin: `publicrecords/tennis-scores-api`. API: `POST https://api.apify.com/v2/acts/publicrecords~tennis-scores-api/run-sync-get-dataset-items`. n8n: HTTP Request node to that URL with an Apify token in credentials.

## Sources and licenses

- Store API https://api.apify.com/v2/store?username=publicrecords&limit=100 on 27 November 2026, 10:50 AM America/Toronto.
- Store search on 27 November 2026, 10:51-10:54 AM America/Toronto.
- No FMF Tools overlap is recorded for this Actor in inventory.json.
- Related Public Records Actors: [Sports Odds API: BetRivers, Unibet, Paf, Svenska Spel](https://geminigeorge22.github.io/publicrecords-comparisons/actors/sports-odds-api/)
- Datasets (CC0): https://geminigeorge22.github.io/publicrecords-comparisons/comparisons.jsonl · https://huggingface.co/datasets/Publicrecords/apify-ai-tools-comparisons
- Site templates: MIT. Datasets: CC0 1.0.
