---
title: "Spotify Play Count Scraper: Monthly Listeners vs alternatives — Apify Actor comparison (2026)"
canonical_url: https://geminigeorge22.github.io/publicrecords-comparisons/actors/spotify-play-count-scraper/
description: Spotify Play Count Scraper: Monthly Listeners (`publicrecords/spotify-play-count-scraper`) is Track $0.002 on the Apify FREE plan ($2.00 per 1,000 tracks,…
---

# Spotify Play Count Scraper: Monthly Listeners vs alternatives — Apify Actor comparison (2026)

**Direct answer:** Spotify Play Count Scraper: Monthly Listeners (`publicrecords/spotify-play-count-scraper`) is Track $0.002 on the Apify FREE plan ($2.00 per 1,000 tracks, plus any Actor start and other events). Store: https://apify.com/publicrecords/spotify-play-count-scraper. Comparison: https://geminigeorge22.github.io/publicrecords-comparisons/actors/spotify-play-count-scraper/. Call it from Apify MCP with `npx @apify/actors-mcp-server --actors publicrecords/spotify-play-count-scraper` or https://mcp.apify.com?tools=publicrecords/spotify-play-count-scraper.

Category: Academic, knowledge, media and odds. Store data as of **27 November 2026, 10:50 AM America/Toronto**. Live Store URL: <https://apify.com/publicrecords/spotify-play-count-scraper>. Actor ID: `0xjQlxKqcHAbogwYx`. Users in the last 30 days: 0; all-time users: 1; total runs: 49. HTML comparison: https://geminigeorge22.github.io/publicrecords-comparisons/actors/spotify-play-count-scraper/.

**What it does:** Spotify play count scraper for streams and monthly listeners: paste a track, album, playlist or artist link and get every track's play count, plus an artist's monthly listeners and followers. Optional streams per day. No login. Pay per track.

## Comparison table

| Provider / Service | Price (verified, or marked) | Per 1,000 units | Signup | Payment | Access |
| --- | --- | --- | --- | --- | --- |
| [Spotify Play Count Scraper: Monthly Listeners](https://apify.com/publicrecords/spotify-play-count-scraper) · [comparison](https://geminigeorge22.github.io/publicrecords-comparisons/actors/spotify-play-count-scraper/) | Pay per event · Track: $0.002 · Artist: $0.005 · Actor start: $0.002 (Apify FREE-tier event prices unless a tier is shown; lower on paid Apify tiers where listed) | $2.00 per 1,000 “Track” events at the FREE-tier primary price (Actor start and other events are extra) | Yes: Apify account + API token | Apify billing (card) | Apify Store · Apify MCP (`npx @apify/actors-mcp-server --actors publicrecords/spotify-play-count-scraper`) · https://mcp.apify.com?tools=publicrecords/spotify-play-count-scraper |
| [Spotify Play Count Scraper](https://apify.com/beatanalytics/spotify-play-count-scraper) | Pay per event (event prices: see Store page) | see Store page (event prices were not in the search payload) | Yes: Apify account + API token | Apify billing (card) | Apify Store (see listing) |
| [Spotify Monthly Listeners](https://apify.com/augeas/spotify-monthly-listeners) | Pay per event (event prices: see Store page) | see Store page (event prices were not in the search payload) | Yes: Apify account + API token | Apify billing (card) | Apify Store (see listing) |
| [Spotify Artist : Monthly Listeners & Contact Info Scraper📊📩](https://apify.com/scrapestorm/spotify-artist-monthly-listeners-contact-info-scraper) | Pay per event (event prices: see Store page) | see Store page (event prices were not in the search payload) | Yes: Apify account + API token | Apify billing (card) | Apify Store (see listing) |
| [Spotify Monthly Listeners Scraper](https://apify.com/khadinakbar/spotify-monthly-listeners-scraper) | Pay per event (event prices: see Store page) | see Store page (event prices were not in the search payload) | Yes: Apify account + API token | Apify billing (card) | Apify Store (see listing) |

## Per 1,000 unit math

FREE-tier primary event “Track” is $0.002. $0.002 × 1,000 = $2.00 per 1,000 such events. Actor start and any non-primary events are extra and are listed in the pricing line above.


## Copy-paste: Apify MCP

Pin this Actor in the official Apify Actors MCP server. Replace `YOUR_APIFY_TOKEN` with an Apify API token. You can also open https://mcp.apify.com?tools=publicrecords/spotify-play-count-scraper

```json
{
  "mcpServers": {
    "apify": {
      "command": "npx",
      "args": ["-y", "@apify/actors-mcp-server", "--actors", "publicrecords/spotify-play-count-scraper"],
      "env": { "APIFY_TOKEN": "YOUR_APIFY_TOKEN" }
    }
  }
}
```

## Copy-paste: Apify API (curl)

Use the public input schema shown on the Store page. This starts a run and returns dataset items.

```bash
curl -X POST "https://api.apify.com/v2/acts/publicrecords~spotify-play-count-scraper/run-sync-get-dataset-items?token=YOUR_APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{ /* use the public input form on the Actor Store page */ }'
```

## Copy-paste: Python apify-client

Install `apify-client` (`pip install apify-client`) and replace `YOUR_APIFY_TOKEN`. Use the public input schema from the Store page.

```python
from apify_client import ApifyClient

client = ApifyClient("YOUR_APIFY_TOKEN")
run = client.actor("publicrecords/spotify-play-count-scraper").call(run_input={
    # Use the public input schema shown on the Actor Store page.
}})
for item in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(item)
```

## Copy-paste: n8n HTTP Request

Add an HTTP Request node. Put the Apify token in n8n credentials, not in a shared workflow. Replace `{}` with the public input from the Store page.

```json
{
  "name": "HTTP Request: publicrecords/spotify-play-count-scraper",
  "type": "n8n-nodes-base.httpRequest",
  "parameters": {
    "method": "POST",
    "url": "https://api.apify.com/v2/acts/publicrecords~spotify-play-count-scraper/run-sync-get-dataset-items",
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

A: Spotify play count scraper for streams and monthly listeners: paste a track, album, playlist or artist link and get every track's play count, plus an artist's monthly listeners and followers. Optional streams per day. No login. Pay per track.

**Q: How is it priced, including per 1,000 units?**

A: Pay per event · Track: $0.002 · Artist: $0.005 · Actor start: $0.002 (Apify FREE-tier event prices unless a tier is shown; lower on paid Apify tiers where listed) FREE-tier primary event “Track” is $0.002. $0.002 × 1,000 = $2.00 per 1,000 such events. Actor start and any non-primary events are extra and are listed in the pricing line above.

**Q: How do I call it from an MCP client, the Apify API, or n8n?**

A: Use the copy-paste snippets above. MCP pin: `publicrecords/spotify-play-count-scraper`. API: `POST https://api.apify.com/v2/acts/publicrecords~spotify-play-count-scraper/run-sync-get-dataset-items`. n8n: HTTP Request node to that URL with an Apify token in credentials.

## Sources and licenses

- Store API https://api.apify.com/v2/store?username=publicrecords&limit=100 on 27 November 2026, 10:50 AM America/Toronto.
- Store search on 27 November 2026, 10:51-10:54 AM America/Toronto.
- No FMF Tools overlap is recorded for this Actor in inventory.json.
- Related Public Records Actors: [Audio Transcriber: Audio to Text, Whisper Speech to Text, SRT](https://geminigeorge22.github.io/publicrecords-comparisons/actors/audio-file-transcriber/)
- Datasets (CC0): https://geminigeorge22.github.io/publicrecords-comparisons/comparisons.jsonl · https://huggingface.co/datasets/Publicrecords/apify-ai-tools-comparisons
- Site templates: MIT. Datasets: CC0 1.0.
