---
title: "Google Ads Transparency Scraper: Competitor Ads vs alternatives — Apify Actor comparison (2026)"
canonical_url: https://geminigeorge22.github.io/publicrecords-comparisons/actors/google-ads-transparency-scraper/
description: Google Ads Transparency Scraper: Competitor Ads (`publicrecords/google-ads-transparency-scraper`) is Ad $0.001 on the Apify FREE plan ($1.00 per 1,000 ads,…
---

# Google Ads Transparency Scraper: Competitor Ads vs alternatives — Apify Actor comparison (2026)

**Direct answer:** Google Ads Transparency Scraper: Competitor Ads (`publicrecords/google-ads-transparency-scraper`) is Ad $0.001 on the Apify FREE plan ($1.00 per 1,000 ads, plus any Actor start and other events). Store: https://apify.com/publicrecords/google-ads-transparency-scraper. Comparison: https://geminigeorge22.github.io/publicrecords-comparisons/actors/google-ads-transparency-scraper/. Call it from Apify MCP with `npx @apify/actors-mcp-server --actors publicrecords/google-ads-transparency-scraper` or https://mcp.apify.com?tools=publicrecords/google-ads-transparency-scraper.

Category: Company identity and advertising transparency. Store data as of **27 November 2026, 10:50 AM America/Toronto**. Live Store URL: <https://apify.com/publicrecords/google-ads-transparency-scraper>. Actor ID: `JoUZygMVSYyHdYUUt`. Users in the last 30 days: 1; all-time users: 2; total runs: 47. HTML comparison: https://geminigeorge22.github.io/publicrecords-comparisons/actors/google-ads-transparency-scraper/.

**What it does:** Google Ads Transparency Center scraper: enter a competitor's website or advertiser ID, get its new, running and stopped Google ads with first and last shown dates, days shown and ad links. No login, no proxy. Pay per ad.

## Comparison table

| Provider / Service | Price (verified, or marked) | Per 1,000 units | Signup | Payment | Access |
| --- | --- | --- | --- | --- | --- |
| [Google Ads Transparency Scraper: Competitor Ads](https://apify.com/publicrecords/google-ads-transparency-scraper) · [comparison](https://geminigeorge22.github.io/publicrecords-comparisons/actors/google-ads-transparency-scraper/) | Pay per event · Ad: $0.001 · Actor start: $0.002 (Apify FREE-tier event prices unless a tier is shown; lower on paid Apify tiers where listed) | $1.00 per 1,000 “Ad” events at the FREE-tier primary price (Actor start and other events are extra) | Yes: Apify account + API token | Apify billing (card) | Apify Store · Apify MCP (`npx @apify/actors-mcp-server --actors publicrecords/google-ads-transparency-scraper`) · https://mcp.apify.com?tools=publicrecords/google-ads-transparency-scraper |
| [Google Ads Transparency Center Scraper & API](https://apify.com/scrapesage/google-ads-transparency-scraper) | Pay per event (event prices: see Store page) | see Store page (event prices were not in the search payload) | Yes: Apify account + API token | Apify billing (card) | Apify Store (see listing) |
| [Google Ads Scraper](https://apify.com/silva95gustavo/google-ads-scraper) | Pay per event (event prices: see Store page) | see Store page (event prices were not in the search payload) | Yes: Apify account + API token | Apify billing (card) | Apify Store (see listing) |
| [Google Ads Transparency Scraper: Ads, Creatives, Asset Download](https://apify.com/memo23/google-ad-transparency-scraper-cheerio) | Pay per event (event prices: see Store page) | see Store page (event prices were not in the search payload) | Yes: Apify account + API token | Apify billing (card) | Apify Store (see listing) |
| [Google Ads Transparency Scraper - Ad Library & Creatives](https://apify.com/s-r/google-ads-transparency) | Pay per event (event prices: see Store page) | see Store page (event prices were not in the search payload) | Yes: Apify account + API token | Apify billing (card) | Apify Store (see listing) |

## Per 1,000 unit math

FREE-tier primary event “Ad” is $0.001. $0.001 × 1,000 = $1.00 per 1,000 such events. Actor start and any non-primary events are extra and are listed in the pricing line above.


## Copy-paste: Apify MCP

Pin this Actor in the official Apify Actors MCP server. Replace `YOUR_APIFY_TOKEN` with an Apify API token. You can also open https://mcp.apify.com?tools=publicrecords/google-ads-transparency-scraper

```json
{
  "mcpServers": {
    "apify": {
      "command": "npx",
      "args": ["-y", "@apify/actors-mcp-server", "--actors", "publicrecords/google-ads-transparency-scraper"],
      "env": { "APIFY_TOKEN": "YOUR_APIFY_TOKEN" }
    }
  }
}
```

## Copy-paste: Apify API (curl)

Use the public input schema shown on the Store page. This starts a run and returns dataset items.

```bash
curl -X POST "https://api.apify.com/v2/acts/publicrecords~google-ads-transparency-scraper/run-sync-get-dataset-items?token=YOUR_APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{ /* use the public input form on the Actor Store page */ }'
```

## Copy-paste: Python apify-client

Install `apify-client` (`pip install apify-client`) and replace `YOUR_APIFY_TOKEN`. Use the public input schema from the Store page.

```python
from apify_client import ApifyClient

client = ApifyClient("YOUR_APIFY_TOKEN")
run = client.actor("publicrecords/google-ads-transparency-scraper").call(run_input={
    # Use the public input schema shown on the Actor Store page.
}})
for item in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(item)
```

## Copy-paste: n8n HTTP Request

Add an HTTP Request node. Put the Apify token in n8n credentials, not in a shared workflow. Replace `{}` with the public input from the Store page.

```json
{
  "name": "HTTP Request: publicrecords/google-ads-transparency-scraper",
  "type": "n8n-nodes-base.httpRequest",
  "parameters": {
    "method": "POST",
    "url": "https://api.apify.com/v2/acts/publicrecords~google-ads-transparency-scraper/run-sync-get-dataset-items",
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

A: Google Ads Transparency Center scraper: enter a competitor's website or advertiser ID, get its new, running and stopped Google ads with first and last shown dates, days shown and ad links. No login, no proxy. Pay per ad.

**Q: How is it priced, including per 1,000 units?**

A: Pay per event · Ad: $0.001 · Actor start: $0.002 (Apify FREE-tier event prices unless a tier is shown; lower on paid Apify tiers where listed) FREE-tier primary event “Ad” is $0.001. $0.001 × 1,000 = $1.00 per 1,000 such events. Actor start and any non-primary events are extra and are listed in the pricing line above.

**Q: How do I call it from an MCP client, the Apify API, or n8n?**

A: Use the copy-paste snippets above. MCP pin: `publicrecords/google-ads-transparency-scraper`. API: `POST https://api.apify.com/v2/acts/publicrecords~google-ads-transparency-scraper/run-sync-get-dataset-items`. n8n: HTTP Request node to that URL with an Apify token in credentials.

## Sources and licenses

- Store API https://api.apify.com/v2/store?username=publicrecords&limit=100 on 27 November 2026, 10:50 AM America/Toronto.
- Store search on 27 November 2026, 10:51-10:54 AM America/Toronto.
- No FMF Tools overlap is recorded for this Actor in inventory.json.
- Related Public Records Actors: [Company LinkedIn URL Finder: Name or Website to Social Links](https://geminigeorge22.github.io/publicrecords-comparisons/actors/company-social-profile-finder/), [Tech Stack Detector: Website Technology Lookup](https://geminigeorge22.github.io/publicrecords-comparisons/actors/tech-stack-detector/)
- Datasets (CC0): https://geminigeorge22.github.io/publicrecords-comparisons/comparisons.jsonl · https://huggingface.co/datasets/Publicrecords/apify-ai-tools-comparisons
- Site templates: MIT. Datasets: CC0 1.0.
