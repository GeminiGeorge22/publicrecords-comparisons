---
title: "Company LinkedIn URL Finder: Name or Website to Social Links vs alternatives — Apify Actor comparison (2026)"
canonical_url: https://geminigeorge22.github.io/publicrecords-comparisons/actors/company-social-profile-finder/
description: Company LinkedIn URL Finder: Name or Website to Social Links (`publicrecords/company-social-profile-finder`) is Entity resolved $0.02 on the Apify FREE plan…
---

# Company LinkedIn URL Finder: Name or Website to Social Links vs alternatives — Apify Actor comparison (2026)

**Direct answer:** Company LinkedIn URL Finder: Name or Website to Social Links (`publicrecords/company-social-profile-finder`) is Entity resolved $0.02 on the Apify FREE plan ($20.00 per 1,000 entity resolveds, plus any Actor start and other events). Store: https://apify.com/publicrecords/company-social-profile-finder. Comparison: https://geminigeorge22.github.io/publicrecords-comparisons/actors/company-social-profile-finder/. Call it from Apify MCP with `npx @apify/actors-mcp-server --actors publicrecords/company-social-profile-finder` or https://mcp.apify.com?tools=publicrecords/company-social-profile-finder.

Category: Company identity and advertising transparency. Store data as of **27 November 2026, 10:50 AM America/Toronto**. Live Store URL: <https://apify.com/publicrecords/company-social-profile-finder>. Actor ID: `fSxx6ReGXxolxxABe`. Users in the last 30 days: 1; all-time users: 7; total runs: 799. HTML comparison: https://geminigeorge22.github.io/publicrecords-comparisons/actors/company-social-profile-finder/.

**What it does:** Find a company's LinkedIn URL from its name, website or Google Maps listing, plus X, YouTube, Instagram and Facebook handles, with evidence. LinkedIn is found from the company's own site, not verified against LinkedIn; Instagram and Facebook are also from the site, not platform-verified.

## Comparison table

| Provider / Service | Price (verified, or marked) | Per 1,000 units | Signup | Payment | Access |
| --- | --- | --- | --- | --- | --- |
| [Company LinkedIn URL Finder: Name or Website to Social Links](https://apify.com/publicrecords/company-social-profile-finder) · [comparison](https://geminigeorge22.github.io/publicrecords-comparisons/actors/company-social-profile-finder/) | Pay per event · Entity resolved: $0.02 (FREE) / $0.018 (Bronze) / $0.016 (Silver-Diamond) · Identity change: $0.01 (FREE) / $0.009 (Bronze) / $0.008 (Silver-Diamond) · Actor start: $0.0092 (Apify FREE-tier event prices unless a tier is shown; lower on paid Apify tiers where listed) | $20.00 per 1,000 “Entity resolved” events at the FREE-tier primary price (Actor start and other events are extra) | Yes: Apify account + API token | Apify billing (card) | Apify Store · Apify MCP (`npx @apify/actors-mcp-server --actors publicrecords/company-social-profile-finder`) · https://mcp.apify.com?tools=publicrecords/company-social-profile-finder |
| [LinkedIn Company URL - Mass Profile Finder (no cookie scraper)](https://apify.com/anchor/linkedin-company-url-finder) | Pay per event (event prices: see Store page) | see Store page (event prices were not in the search payload) | Yes: Apify account + API token | Apify billing (card) | Apify Store (see listing) |
| [LinkedIn Company Finder - Company Page URL From Any Domain](https://apify.com/s-r/free-linkedin-company-finder---linkedin-address-from-any-site) | Pay per event (event prices: see Store page) | see Store page (event prices were not in the search payload) | Yes: Apify account + API token | Apify billing (card) | Apify Store (see listing) |
| [Social Media Profile Finder - Company & Brand Socials](https://apify.com/seemuapps/social-profile-finder) | Pay per event (event prices: see Store page) | see Store page (event prices were not in the search payload) | Yes: Apify account + API token | Apify billing (card) | Apify Store (see listing) |
| [Social Profile Finder \| Username Search API](https://apify.com/xtech/social-media-finder-pro) | Pay per event (event prices: see Store page) | see Store page (event prices were not in the search payload) | Yes: Apify account + API token | Apify billing (card) | Apify Store (see listing) |

## Per 1,000 unit math

FREE-tier primary event “Entity resolved” is $0.02. $0.02 × 1,000 = $20.00 per 1,000 such events. Actor start and any non-primary events are extra and are listed in the pricing line above.


## Copy-paste: Apify MCP

Pin this Actor in the official Apify Actors MCP server. Replace `YOUR_APIFY_TOKEN` with an Apify API token. You can also open https://mcp.apify.com?tools=publicrecords/company-social-profile-finder

```json
{
  "mcpServers": {
    "apify": {
      "command": "npx",
      "args": ["-y", "@apify/actors-mcp-server", "--actors", "publicrecords/company-social-profile-finder"],
      "env": { "APIFY_TOKEN": "YOUR_APIFY_TOKEN" }
    }
  }
}
```

## Copy-paste: Apify API (curl)

Use the public input schema shown on the Store page. This starts a run and returns dataset items.

```bash
curl -X POST "https://api.apify.com/v2/acts/publicrecords~company-social-profile-finder/run-sync-get-dataset-items?token=YOUR_APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{ /* use the public input form on the Actor Store page */ }'
```

## Copy-paste: Python apify-client

Install `apify-client` (`pip install apify-client`) and replace `YOUR_APIFY_TOKEN`. Use the public input schema from the Store page.

```python
from apify_client import ApifyClient

client = ApifyClient("YOUR_APIFY_TOKEN")
run = client.actor("publicrecords/company-social-profile-finder").call(run_input={
    # Use the public input schema shown on the Actor Store page.
}})
for item in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(item)
```

## Copy-paste: n8n HTTP Request

Add an HTTP Request node. Put the Apify token in n8n credentials, not in a shared workflow. Replace `{}` with the public input from the Store page.

```json
{
  "name": "HTTP Request: publicrecords/company-social-profile-finder",
  "type": "n8n-nodes-base.httpRequest",
  "parameters": {
    "method": "POST",
    "url": "https://api.apify.com/v2/acts/publicrecords~company-social-profile-finder/run-sync-get-dataset-items",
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

A: Find a company's LinkedIn URL from its name, website or Google Maps listing, plus X, YouTube, Instagram and Facebook handles, with evidence. LinkedIn is found from the company's own site, not verified against LinkedIn; Instagram and Facebook are also from the site, not platform-verified.

**Q: How is it priced, including per 1,000 units?**

A: Pay per event · Entity resolved: $0.02 (FREE) / $0.018 (Bronze) / $0.016 (Silver-Diamond) · Identity change: $0.01 (FREE) / $0.009 (Bronze) / $0.008 (Silver-Diamond) · Actor start: $0.0092 (Apify FREE-tier event prices unless a tier is shown; lower on paid Apify tiers where listed) FREE-tier primary event “Entity resolved” is $0.02. $0.02 × 1,000 = $20.00 per 1,000 such events. Actor start and any non-primary events are extra and are listed in the pricing line above.

**Q: How do I call it from an MCP client, the Apify API, or n8n?**

A: Use the copy-paste snippets above. MCP pin: `publicrecords/company-social-profile-finder`. API: `POST https://api.apify.com/v2/acts/publicrecords~company-social-profile-finder/run-sync-get-dataset-items`. n8n: HTTP Request node to that URL with an Apify token in credentials.

## Sources and licenses

- Store API https://api.apify.com/v2/store?username=publicrecords&limit=100 on 27 November 2026, 10:50 AM America/Toronto.
- Store search on 27 November 2026, 10:51-10:54 AM America/Toronto.
- No FMF Tools overlap is recorded for this Actor in inventory.json.
- Related Public Records Actors: [Tech Stack Detector: Website Technology Lookup](https://geminigeorge22.github.io/publicrecords-comparisons/actors/tech-stack-detector/)
- Datasets (CC0): https://geminigeorge22.github.io/publicrecords-comparisons/comparisons.jsonl · https://huggingface.co/datasets/Publicrecords/apify-ai-tools-comparisons
- Site templates: MIT. Datasets: CC0 1.0.
