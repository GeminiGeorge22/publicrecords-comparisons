---
title: "Sports Odds API: BetRivers, Unibet, Paf, Svenska Spel vs alternatives — Apify Actor comparison (2026)"
canonical_url: https://geminigeorge22.github.io/publicrecords-comparisons/actors/sports-odds-api/
description: Sports Odds API: BetRivers, Unibet, Paf, Svenska Spel (`publicrecords/sports-odds-api`) is Game with main-line odds from every selected book $0.01 on the…
---

# Sports Odds API: BetRivers, Unibet, Paf, Svenska Spel vs alternatives — Apify Actor comparison (2026)

**Direct answer:** Sports Odds API: BetRivers, Unibet, Paf, Svenska Spel (`publicrecords/sports-odds-api`) is Game with main-line odds from every selected book $0.01 on the Apify FREE plan ($10.00 per 1,000 game with main-line odds from every selected books, plus any Actor start and other events). Store: https://apify.com/publicrecords/sports-odds-api. Comparison: https://geminigeorge22.github.io/publicrecords-comparisons/actors/sports-odds-api/. Call it from Apify MCP with `npx @apify/actors-mcp-server --actors publicrecords/sports-odds-api` or https://mcp.apify.com?tools=publicrecords/sports-odds-api.

Category: Academic, knowledge, media and odds. Store data as of **27 November 2026, 10:50 AM America/Toronto**. Live Store URL: <https://apify.com/publicrecords/sports-odds-api>. Actor ID: `aeNdZpKsIz0M7IQfb`. Users in the last 30 days: 2; all-time users: 5; total runs: 61. HTML comparison: https://geminigeorge22.github.io/publicrecords-comparisons/actors/sports-odds-api/.

**What it does:** Sports odds API: live and pre-game odds from BetRivers (12 US states + Ontario), Unibet (7 countries), Paf, Svenska Spel and ATG in one call. One row per game with every book's price and the best price per outcome. No API key. Pay per game.

## Comparison table

| Provider / Service | Price (verified, or marked) | Per 1,000 units | Signup | Payment | Access |
| --- | --- | --- | --- | --- | --- |
| [Sports Odds API: BetRivers, Unibet, Paf, Svenska Spel](https://apify.com/publicrecords/sports-odds-api) · [comparison](https://geminigeorge22.github.io/publicrecords-comparisons/actors/sports-odds-api/) | Pay per event · Game with main-line odds from every selected book: $0.01 (FREE) / $0.0095 (Bronze) / $0.009 (Silver) / $0.0085 (Gold+) · Game with every market (props, alternates) from every selected book: $0.03 (FREE) / $0.0285 (Bronze) / $0.027 (Silver) / $0.0255 (Gold+) · Actor start: $0.005 (Apify FREE-tier event prices unless a tier is shown; lower on paid Apify tiers where listed) | $10.00 per 1,000 “Game with main-line odds from every selected book” events at the FREE-tier primary price (Actor start and other events are extra) | Yes: Apify account + API token | Apify billing (card) | Apify Store · Apify MCP (`npx @apify/actors-mcp-server --actors publicrecords/sports-odds-api`) · https://mcp.apify.com?tools=publicrecords/sports-odds-api |
| [Sports Betting Odds Scraper & Pinnacle API — NFL, NBA, Soccer](https://apify.com/zhorex/sports-odds-aggregator) | Pay per event (event prices: see Store page) | see Store page (event prices were not in the search payload) | Yes: Apify account + API token | Apify billing (card) | Apify Store (see listing) |
| [Sports Betting Odds Scraper - NFL, NBA, MLB, NHL, Soccer, Golf](https://apify.com/seemuapps/sports-odds-scraper) | Pay per event (event prices: see Store page) | see Store page (event prices were not in the search payload) | Yes: Apify account + API token | Apify billing (card) | Apify Store (see listing) |
| [Sports Betting Odds: NBA, NFL, MLB & NHL Odds, Closing Lines](https://apify.com/sports-odds-lab/nba-nfl-mlb-nhl-odds) | Pay per event (event prices: see Store page) | see Store page (event prices were not in the search payload) | Yes: Apify account + API token | Apify billing (card) | Apify Store (see listing) |
| [Sports Betting Odds Scraper - Live Lines, Arbitrage & +EV](https://apify.com/scrapesage/sports-betting-odds-scraper) | Pay per event (event prices: see Store page) | see Store page (event prices were not in the search payload) | Yes: Apify account + API token | Apify billing (card) | Apify Store (see listing) |

## Per 1,000 unit math

FREE-tier primary event “Game with main-line odds from every selected book” is $0.01. $0.01 × 1,000 = $10.00 per 1,000 such events. Actor start and any non-primary events are extra and are listed in the pricing line above.


## Copy-paste: Apify MCP

Pin this Actor in the official Apify Actors MCP server. Replace `YOUR_APIFY_TOKEN` with an Apify API token. You can also open https://mcp.apify.com?tools=publicrecords/sports-odds-api

```json
{
  "mcpServers": {
    "apify": {
      "command": "npx",
      "args": ["-y", "@apify/actors-mcp-server", "--actors", "publicrecords/sports-odds-api"],
      "env": { "APIFY_TOKEN": "YOUR_APIFY_TOKEN" }
    }
  }
}
```

## Copy-paste: Apify API (curl)

Use the public input schema shown on the Store page. This starts a run and returns dataset items.

```bash
curl -X POST "https://api.apify.com/v2/acts/publicrecords~sports-odds-api/run-sync-get-dataset-items?token=YOUR_APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{ /* use the public input form on the Actor Store page */ }'
```

## Copy-paste: Python apify-client

Install `apify-client` (`pip install apify-client`) and replace `YOUR_APIFY_TOKEN`. Use the public input schema from the Store page.

```python
from apify_client import ApifyClient

client = ApifyClient("YOUR_APIFY_TOKEN")
run = client.actor("publicrecords/sports-odds-api").call(run_input={
    # Use the public input schema shown on the Actor Store page.
}})
for item in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(item)
```

## Copy-paste: n8n HTTP Request

Add an HTTP Request node. Put the Apify token in n8n credentials, not in a shared workflow. Replace `{}` with the public input from the Store page.

```json
{
  "name": "HTTP Request: publicrecords/sports-odds-api",
  "type": "n8n-nodes-base.httpRequest",
  "parameters": {
    "method": "POST",
    "url": "https://api.apify.com/v2/acts/publicrecords~sports-odds-api/run-sync-get-dataset-items",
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

A: Sports odds API: live and pre-game odds from BetRivers (12 US states + Ontario), Unibet (7 countries), Paf, Svenska Spel and ATG in one call. One row per game with every book's price and the best price per outcome. No API key. Pay per game.

**Q: How is it priced, including per 1,000 units?**

A: Pay per event · Game with main-line odds from every selected book: $0.01 (FREE) / $0.0095 (Bronze) / $0.009 (Silver) / $0.0085 (Gold+) · Game with every market (props, alternates) from every selected book: $0.03 (FREE) / $0.0285 (Bronze) / $0.027 (Silver) / $0.0255 (Gold+) · Actor start: $0.005 (Apify FREE-tier event prices unless a tier is shown; lower on paid Apify tiers where listed) FREE-tier primary event “Game with main-line odds from every selected book” is $0.01. $0.01 × 1,000 = $10.00 per 1,000 such events. Actor start and any non-primary events are extra and are listed in the pricing line above.

**Q: How do I call it from an MCP client, the Apify API, or n8n?**

A: Use the copy-paste snippets above. MCP pin: `publicrecords/sports-odds-api`. API: `POST https://api.apify.com/v2/acts/publicrecords~sports-odds-api/run-sync-get-dataset-items`. n8n: HTTP Request node to that URL with an Apify token in credentials.

## Sources and licenses

- Store API https://api.apify.com/v2/store?username=publicrecords&limit=100 on 27 November 2026, 10:50 AM America/Toronto.
- Store search on 27 November 2026, 10:51-10:54 AM America/Toronto.
- No FMF Tools overlap is recorded for this Actor in inventory.json.
- Related Public Records Actors: [Tennis Scores API: ATP & WTA Live Scores, Results, Rankings](https://geminigeorge22.github.io/publicrecords-comparisons/actors/tennis-scores-api/)
- Datasets (CC0): https://geminigeorge22.github.io/publicrecords-comparisons/comparisons.jsonl · https://huggingface.co/datasets/Publicrecords/apify-ai-tools-comparisons
- Site templates: MIT. Datasets: CC0 1.0.
