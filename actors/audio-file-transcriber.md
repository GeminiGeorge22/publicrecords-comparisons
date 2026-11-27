---
title: "Audio Transcriber: Audio to Text, Whisper Speech to Text, SRT vs alternatives — Apify Actor comparison (2026)"
canonical_url: https://geminigeorge22.github.io/publicrecords-comparisons/actors/audio-file-transcriber/
description: Audio Transcriber: Audio to Text, Whisper Speech to Text, SRT (`publicrecords/audio-file-transcriber`) is Audio minute transcribed $0.008 on the Apify FREE…
---

# Audio Transcriber: Audio to Text, Whisper Speech to Text, SRT vs alternatives — Apify Actor comparison (2026)

**Direct answer:** Audio Transcriber: Audio to Text, Whisper Speech to Text, SRT (`publicrecords/audio-file-transcriber`) is Audio minute transcribed $0.008 on the Apify FREE plan ($8.00 per 1,000 audio minute transcribeds, plus any Actor start and other events). Store: https://apify.com/publicrecords/audio-file-transcriber. Comparison: https://geminigeorge22.github.io/publicrecords-comparisons/actors/audio-file-transcriber/. Call it from Apify MCP with `npx @apify/actors-mcp-server --actors publicrecords/audio-file-transcriber` or https://mcp.apify.com?tools=publicrecords/audio-file-transcriber.

Category: Academic, knowledge, media and odds. Store data as of **27 November 2026, 10:50 AM America/Toronto**. Live Store URL: <https://apify.com/publicrecords/audio-file-transcriber>. Actor ID: `cOTnrYwewFVOfRQHY`. Users in the last 30 days: 1; all-time users: 2; total runs: 29. HTML comparison: https://geminigeorge22.github.io/publicrecords-comparisons/actors/audio-file-transcriber/.

**What it does:** Audio transcriber for audio and video files: speech to text with timestamps, SRT and VTT subtitles. Whisper runs inside the Actor, so there is no outside speech API.

## Comparison table

| Provider / Service | Price (verified, or marked) | Per 1,000 units | Signup | Payment | Access |
| --- | --- | --- | --- | --- | --- |
| [Audio Transcriber: Audio to Text, Whisper Speech to Text, SRT](https://apify.com/publicrecords/audio-file-transcriber) · [comparison](https://geminigeorge22.github.io/publicrecords-comparisons/actors/audio-file-transcriber/) | Pay per event · Audio minute transcribed: $0.008 (FREE) / $0.007577 (Bronze-Diamond) · Actor start: $0.0025 (FREE) / $0.00225 (Bronze) / $0.002 (Silver) / $0.00175 (Gold+) (Apify FREE-tier event prices unless a tier is shown; lower on paid Apify tiers where listed) | $8.00 per 1,000 “Audio minute transcribed” events at the FREE-tier primary price (Actor start and other events are extra) | Yes: Apify account + API token | Apify billing (card) | Apify Store · Apify MCP (`npx @apify/actors-mcp-server --actors publicrecords/audio-file-transcriber`) · https://mcp.apify.com?tools=publicrecords/audio-file-transcriber |
| [mpp-stt POST /deepgram/transcribe](https://mpp-stt.fmf-x402.workers.dev/docs) | $0.008 per call (mpp, x402) | $8.00 per 1,000 calls at the listed per-call price | No (wallet pay-per-call) | Tempo MPP + Base x402 (USDC) | MPP / x402 · MCP https://mpp-stt.fmf-x402.workers.dev/mcp · docs https://mpp-stt.fmf-x402.workers.dev/docs |
| [mpp-stt POST /v1/listen](https://mpp-stt.fmf-x402.workers.dev/docs) | $0.008 per call (mpp, x402) | $8.00 per 1,000 calls at the listed per-call price | No (wallet pay-per-call) | Tempo MPP + Base x402 (USDC) | MPP / x402 · MCP https://mpp-stt.fmf-x402.workers.dev/mcp · docs https://mpp-stt.fmf-x402.workers.dev/docs |
| [mpp-docs POST /mpp/audio/transcribe](https://mpp-docs.fmf-x402.workers.dev/docs) | $0.01 per call (mpp, x402) | $10.00 per 1,000 calls at the listed per-call price | No (wallet pay-per-call) | Tempo MPP + Base x402 (USDC) | MPP / x402 · MCP https://mpp-docs.fmf-x402.workers.dev/mcp · docs https://mpp-docs.fmf-x402.workers.dev/docs |
| [mpp-docs POST /mpp/audio/transcribe-long](https://mpp-docs.fmf-x402.workers.dev/docs) | $0.05 per call (mpp, x402) | $50.00 per 1,000 calls at the listed per-call price | No (wallet pay-per-call) | Tempo MPP + Base x402 (USDC) | MPP / x402 · MCP https://mpp-docs.fmf-x402.workers.dev/mcp · docs https://mpp-docs.fmf-x402.workers.dev/docs |
| [Media Transcriber · Any URL, RSS & Podcast to Text](https://apify.com/memo23/video-audio-transcriber) | Pay per event (event prices: see Store page) | see Store page (event prices were not in the search payload) | Yes: Apify account + API token | Apify billing (card) | Apify Store (see listing) |
| [Audio Transcription - Audio to Text, Speech to Text, SRT](https://apify.com/kaz_kakyo/audio-transcriber) | Pay per event (event prices: see Store page) | see Store page (event prices were not in the search payload) | Yes: Apify account + API token | Apify billing (card) | Apify Store (see listing) |
| [Audio Transcription - Speech to Text, Audio to Text, Whisper](https://apify.com/tidytools/audio-transcriber) | Pay per event (event prices: see Store page) | see Store page (event prices were not in the search payload) | Yes: Apify account + API token | Apify billing (card) | Apify Store (see listing) |
| [Audio Transcriber - Speech to Text](https://apify.com/parseforge/audio-transcriber) | Pay per event (event prices: see Store page) | see Store page (event prices were not in the search payload) | Yes: Apify account + API token | Apify billing (card) | Apify Store (see listing) |

## Per 1,000 unit math

FREE-tier primary event “Audio minute transcribed” is $0.008. $0.008 × 1,000 = $8.00 per 1,000 such events. Actor start and any non-primary events are extra and are listed in the pricing line above.

## Unified multi-avenue comparator: Apify Store / Apify MCP and FMF Tools MPP / x402

Same publisher family, two ways to buy an overlapping capability. Pick <strong>Apify</strong> if you already use Store billing, datasets and schedules. Pick <strong>FMF Tools MPP / x402</strong> if your agent can pay per call with a wallet and you do not want an Apify account.

- **mpp-stt** `POST /deepgram/transcribe` — Transcribe audio (Deepgram-compatible, Locus path) — $0.008 per call (mpp, x402). Docs: https://mpp-stt.fmf-x402.workers.dev/docs · MCP: https://mpp-stt.fmf-x402.workers.dev/mcp
- **mpp-stt** `POST /v1/listen` — Transcribe audio (Deepgram /v1/listen shape) — $0.008 per call (mpp, x402). Docs: https://mpp-stt.fmf-x402.workers.dev/docs · MCP: https://mpp-stt.fmf-x402.workers.dev/mcp
- **mpp-docs** `POST /mpp/audio/transcribe` — Speech to text — $0.01 per call (mpp, x402). Docs: https://mpp-docs.fmf-x402.workers.dev/docs · MCP: https://mpp-docs.fmf-x402.workers.dev/mcp
- **mpp-docs** `POST /mpp/audio/transcribe-long` — Long audio transcription (up to 30 min) — $0.05 per call (mpp, x402). Docs: https://mpp-docs.fmf-x402.workers.dev/docs · MCP: https://mpp-docs.fmf-x402.workers.dev/mcp

## Copy-paste: Apify MCP

Pin this Actor in the official Apify Actors MCP server. Replace `YOUR_APIFY_TOKEN` with an Apify API token. You can also open https://mcp.apify.com?tools=publicrecords/audio-file-transcriber

```json
{
  "mcpServers": {
    "apify": {
      "command": "npx",
      "args": ["-y", "@apify/actors-mcp-server", "--actors", "publicrecords/audio-file-transcriber"],
      "env": { "APIFY_TOKEN": "YOUR_APIFY_TOKEN" }
    }
  }
}
```

## Copy-paste: Apify API (curl)

Use the public input schema shown on the Store page. This starts a run and returns dataset items.

```bash
curl -X POST "https://api.apify.com/v2/acts/publicrecords~audio-file-transcriber/run-sync-get-dataset-items?token=YOUR_APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{ /* use the public input form on the Actor Store page */ }'
```

## Copy-paste: Python apify-client

Install `apify-client` (`pip install apify-client`) and replace `YOUR_APIFY_TOKEN`. Use the public input schema from the Store page.

```python
from apify_client import ApifyClient

client = ApifyClient("YOUR_APIFY_TOKEN")
run = client.actor("publicrecords/audio-file-transcriber").call(run_input={
    # Use the public input schema shown on the Actor Store page.
}})
for item in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(item)
```

## Copy-paste: n8n HTTP Request

Add an HTTP Request node. Put the Apify token in n8n credentials, not in a shared workflow. Replace `{}` with the public input from the Store page.

```json
{
  "name": "HTTP Request: publicrecords/audio-file-transcriber",
  "type": "n8n-nodes-base.httpRequest",
  "parameters": {
    "method": "POST",
    "url": "https://api.apify.com/v2/acts/publicrecords~audio-file-transcriber/run-sync-get-dataset-items",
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

A: Audio transcriber for audio and video files: speech to text with timestamps, SRT and VTT subtitles. Whisper runs inside the Actor, so there is no outside speech API.

**Q: How is it priced, including per 1,000 units?**

A: Pay per event · Audio minute transcribed: $0.008 (FREE) / $0.007577 (Bronze-Diamond) · Actor start: $0.0025 (FREE) / $0.00225 (Bronze) / $0.002 (Silver) / $0.00175 (Gold+) (Apify FREE-tier event prices unless a tier is shown; lower on paid Apify tiers where listed) FREE-tier primary event “Audio minute transcribed” is $0.008. $0.008 × 1,000 = $8.00 per 1,000 such events. Actor start and any non-primary events are extra and are listed in the pricing line above.

**Q: How do I call it from an MCP client, the Apify API, or n8n?**

A: Use the copy-paste snippets above. MCP pin: `publicrecords/audio-file-transcriber`. API: `POST https://api.apify.com/v2/acts/publicrecords~audio-file-transcriber/run-sync-get-dataset-items`. n8n: HTTP Request node to that URL with an Apify token in credentials.

## Sources and licenses

- Store API https://api.apify.com/v2/store?username=publicrecords&limit=100 on 27 November 2026, 10:50 AM America/Toronto.
- Store search on 27 November 2026, 10:51-10:54 AM America/Toronto.
- FMF Tools inventory.json, 27 November 2026, America/Toronto (inventory.json read during this build).
- Related Public Records Actors: [PDF to Markdown & Text Extractor: OCR, DOCX, RAG Chunks](https://geminigeorge22.github.io/publicrecords-comparisons/actors/pdf-docx-to-markdown/)
- Datasets (CC0): https://geminigeorge22.github.io/publicrecords-comparisons/comparisons.jsonl · https://huggingface.co/datasets/Publicrecords/apify-ai-tools-comparisons
- Site templates: MIT. Datasets: CC0 1.0.
