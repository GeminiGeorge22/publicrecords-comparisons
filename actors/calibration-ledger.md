---
title: "Calibration Ledger — trust a forecast, with evidence (beta) vs alternatives — Apify Actor comparison (2026)"
canonical_url: https://geminigeorge22.github.io/publicrecords-comparisons/actors/calibration-ledger/
description: Calibration Ledger — trust a forecast, with evidence (beta) (`publicrecords/calibration-ledger`) is Score $0.02 on the Apify FREE plan ($20.00 per 1,000…
---

# Calibration Ledger — trust a forecast, with evidence (beta) vs alternatives — Apify Actor comparison (2026)

**Direct answer:** Calibration Ledger — trust a forecast, with evidence (beta) (`publicrecords/calibration-ledger`) is Score $0.02 on the Apify FREE plan ($20.00 per 1,000 scores, plus any Actor start and other events). Store: https://apify.com/publicrecords/calibration-ledger. Comparison: https://geminigeorge22.github.io/publicrecords-comparisons/actors/calibration-ledger/. Call it from Apify MCP with `npx @apify/actors-mcp-server --actors publicrecords/calibration-ledger` or https://mcp.apify.com?tools=publicrecords/calibration-ledger.

Category: Academic, knowledge, media and odds. Store data as of **27 November 2026, 10:50 AM America/Toronto**. Live Store URL: <https://apify.com/publicrecords/calibration-ledger>. Actor ID: `nff3bVHTmDFCfkTDA`. Users in the last 30 days: 0; all-time users: 1; total runs: 106. HTML comparison: https://geminigeorge22.github.io/publicrecords-comparisons/actors/calibration-ledger/.

**What it does:** Given a claim from an organization (IMF, OECD, Fed/FOMC, SPF, ECB SPF, or a listed issuer), returns that organization's track record: error distribution, intervals, bias, band coverage, worst misses with source links — or honest 'no coverage' (free). Organizations only, never people.

## Comparison table

| Provider / Service | Price (verified, or marked) | Per 1,000 units | Signup | Payment | Access |
| --- | --- | --- | --- | --- | --- |
| [Calibration Ledger — trust a forecast, with evidence (beta)](https://apify.com/publicrecords/calibration-ledger) · [comparison](https://geminigeorge22.github.io/publicrecords-comparisons/actors/calibration-ledger/) | Pay per event · Score: $0.02 · Compare: $0.05 · Issuer: $0.05 · Lookup: $0.02 (FREE) / $0.018 (Bronze) / $0.016 (Silver-Diamond) · Text: $0.03 · Actor start: $0.0006 (Apify FREE-tier event prices unless a tier is shown; lower on paid Apify tiers where listed) | $20.00 per 1,000 “Score” events at the FREE-tier primary price (Actor start and other events are extra) | Yes: Apify account + API token | Apify billing (card) | Apify Store · Apify MCP (`npx @apify/actors-mcp-server --actors publicrecords/calibration-ledger`) · https://mcp.apify.com?tools=publicrecords/calibration-ledger |

## Per 1,000 unit math

FREE-tier primary event “Score” is $0.02. $0.02 × 1,000 = $20.00 per 1,000 such events. Actor start and any non-primary events are extra and are listed in the pricing line above.


## Copy-paste: Apify MCP

Pin this Actor in the official Apify Actors MCP server. Replace `YOUR_APIFY_TOKEN` with an Apify API token. You can also open https://mcp.apify.com?tools=publicrecords/calibration-ledger

```json
{
  "mcpServers": {
    "apify": {
      "command": "npx",
      "args": ["-y", "@apify/actors-mcp-server", "--actors", "publicrecords/calibration-ledger"],
      "env": { "APIFY_TOKEN": "YOUR_APIFY_TOKEN" }
    }
  }
}
```

## Copy-paste: Apify API (curl)

Use the public input schema shown on the Store page. This starts a run and returns dataset items.

```bash
curl -X POST "https://api.apify.com/v2/acts/publicrecords~calibration-ledger/run-sync-get-dataset-items?token=YOUR_APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{ /* use the public input form on the Actor Store page */ }'
```

## Copy-paste: Python apify-client

Install `apify-client` (`pip install apify-client`) and replace `YOUR_APIFY_TOKEN`. Use the public input schema from the Store page.

```python
from apify_client import ApifyClient

client = ApifyClient("YOUR_APIFY_TOKEN")
run = client.actor("publicrecords/calibration-ledger").call(run_input={
    # Use the public input schema shown on the Actor Store page.
}})
for item in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(item)
```

## Copy-paste: n8n HTTP Request

Add an HTTP Request node. Put the Apify token in n8n credentials, not in a shared workflow. Replace `{}` with the public input from the Store page.

```json
{
  "name": "HTTP Request: publicrecords/calibration-ledger",
  "type": "n8n-nodes-base.httpRequest",
  "parameters": {
    "method": "POST",
    "url": "https://api.apify.com/v2/acts/publicrecords~calibration-ledger/run-sync-get-dataset-items",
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

A: Given a claim from an organization (IMF, OECD, Fed/FOMC, SPF, ECB SPF, or a listed issuer), returns that organization's track record: error distribution, intervals, bias, band coverage, worst misses with source links — or honest 'no coverage' (free). Organizations only, never people.

**Q: How is it priced, including per 1,000 units?**

A: Pay per event · Score: $0.02 · Compare: $0.05 · Issuer: $0.05 · Lookup: $0.02 (FREE) / $0.018 (Bronze) / $0.016 (Silver-Diamond) · Text: $0.03 · Actor start: $0.0006 (Apify FREE-tier event prices unless a tier is shown; lower on paid Apify tiers where listed) FREE-tier primary event “Score” is $0.02. $0.02 × 1,000 = $20.00 per 1,000 such events. Actor start and any non-primary events are extra and are listed in the pricing line above.

**Q: How do I call it from an MCP client, the Apify API, or n8n?**

A: Use the copy-paste snippets above. MCP pin: `publicrecords/calibration-ledger`. API: `POST https://api.apify.com/v2/acts/publicrecords~calibration-ledger/run-sync-get-dataset-items`. n8n: HTTP Request node to that URL with an Apify token in credentials.

## Sources and licenses

- Store API https://api.apify.com/v2/store?username=publicrecords&limit=100 on 27 November 2026, 10:50 AM America/Toronto.
- Store search on 27 November 2026, 10:51-10:54 AM America/Toronto.
- No FMF Tools overlap is recorded for this Actor in inventory.json.
- Related Public Records Actors: [Wikipedia Search, ECB Exchange Rates & Treasury Yields](https://geminigeorge22.github.io/publicrecords-comparisons/actors/wikipedia-search/), [Academic Paper Search & DOI Lookup: Crossref Citations](https://geminigeorge22.github.io/publicrecords-comparisons/actors/crossref-papers-doi-lookup/)
- Datasets (CC0): https://geminigeorge22.github.io/publicrecords-comparisons/comparisons.jsonl · https://huggingface.co/datasets/Publicrecords/apify-ai-tools-comparisons
- Site templates: MIT. Datasets: CC0 1.0.
