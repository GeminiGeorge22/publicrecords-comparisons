---
title: "Phone Number Validator: E.164 Format, Country & Line Type vs alternatives — Apify Actor comparison (2026)"
canonical_url: https://geminigeorge22.github.io/publicrecords-comparisons/actors/phone-number-validator/
description: Public Records Phone Number Validator (`publicrecords/phone-number-validator`) validates and formats numbers (valid or possible, E.164, country and line…
---

# Phone Number Validator: E.164 Format, Country & Line Type vs alternatives — Apify Actor comparison (2026)

**Direct answer:** Public Records Phone Number Validator (`publicrecords/phone-number-validator`) validates and formats numbers (valid or possible, E.164, country and line type from the numbering plan). It is not a live carrier lookup. On the live Store payload the primary event is still “Invoice or receipt PDF” at $0.01 (FREE) / $0.009 (Bronze) / $0.008 (Silver) / $0.007 (Gold+) ($10.00 per 1,000 invoice PDFs), plus Actor start $0.001 (FREE) / $0.0009 (Bronze) / $0.0008 (Silver) / $0.0007 (Gold+). The phone-parsed event is $0.001 (FREE) / $0.0009 (Bronze) / $0.0008 (Silver) / $0.0007 (Gold+) (so $1.00 per 1,000 numbers parsed at the FREE-tier price). FMF Tools mpp-utils overlap in inventory.json is IBAN, GS1 and card check-digit endpoints, not a phone validator. Store: https://apify.com/publicrecords/phone-number-validator. MCP: `npx @apify/actors-mcp-server --actors publicrecords/phone-number-validator`.

Category: Email, phone, DNS and tech-stack checks. Store data as of **27 November 2026, 10:50 AM America/Toronto**. Live Store URL: <https://apify.com/publicrecords/phone-number-validator>. Actor ID: `Pn2Kk3vgbnTxR5ZOc`. Users in the last 30 days: 0; all-time users: 1; total runs: 27. HTML comparison: https://geminigeorge22.github.io/publicrecords-comparisons/actors/phone-number-validator/.

**What it does:** Validate and format phone numbers: valid or possible, E.164, country and line type from the numbering plan. Also builds invoice PDFs. Not a live carrier lookup.

## Comparison table

| Provider / Service | Price (verified, or marked) | Per 1,000 units | Signup | Payment | Access |
| --- | --- | --- | --- | --- | --- |
| [Phone Number Validator: E.164 Format, Country & Line Type](https://apify.com/publicrecords/phone-number-validator) · [comparison](https://geminigeorge22.github.io/publicrecords-comparisons/actors/phone-number-validator/) | Pay per event · Invoice or receipt PDF: $0.01 (FREE) / $0.009 (Bronze) / $0.008 (Silver) / $0.007 (Gold+) · Barcode SVG: $0.002 (FREE) / $0.0018 (Bronze) / $0.0016 (Silver) / $0.0014 (Gold+) · Payment URI: $0.001 (FREE) / $0.0009 (Bronze) / $0.0008 (Silver) / $0.0007 (Gold+) · Phone number parsed: $0.001 (FREE) / $0.0009 (Bronze) / $0.0008 (Silver) / $0.0007 (Gold+) · Actor start: $0.001 (FREE) / $0.0009 (Bronze) / $0.0008 (Silver) / $0.0007 (Gold+) (Apify FREE-tier event prices unless a tier is shown; lower on paid Apify tiers where listed) | $10.00 per 1,000 “Invoice or receipt PDF” events at the FREE-tier primary price (Actor start and other events are extra) | Yes: Apify account + API token | Apify billing (card) | Apify Store · Apify MCP (`npx @apify/actors-mcp-server --actors publicrecords/phone-number-validator`) · https://mcp.apify.com?tools=publicrecords/phone-number-validator |
| [mpp-utils POST /id/iban](https://mpp-utils.fmf-x402.workers.dev/docs) | $0.001 per call (mpp, x402) | $1.00 per 1,000 calls at the listed per-call price | No (wallet pay-per-call) | Tempo MPP + Base x402 (USDC) | MPP / x402 · MCP https://mpp-utils.fmf-x402.workers.dev/mcp · docs https://mpp-utils.fmf-x402.workers.dev/docs |
| [mpp-utils POST /id/gs1](https://mpp-utils.fmf-x402.workers.dev/docs) | $0.001 per call (mpp, x402) | $1.00 per 1,000 calls at the listed per-call price | No (wallet pay-per-call) | Tempo MPP + Base x402 (USDC) | MPP / x402 · MCP https://mpp-utils.fmf-x402.workers.dev/mcp · docs https://mpp-utils.fmf-x402.workers.dev/docs |
| [mpp-utils POST /id/card](https://mpp-utils.fmf-x402.workers.dev/docs) | $0.001 per call (mpp, x402) | $1.00 per 1,000 calls at the listed per-call price | No (wallet pay-per-call) | Tempo MPP + Base x402 (USDC) | MPP / x402 · MCP https://mpp-utils.fmf-x402.workers.dev/mcp · docs https://mpp-utils.fmf-x402.workers.dev/docs |
| [Phone Number Validation API - Bulk Validator & Formatter](https://apify.com/pink_comic/phone-number-validation) | Pay per event (event prices: see Store page) | see Store page (event prices were not in the search payload) | Yes: Apify account + API token | Apify billing (card) | Apify Store (see listing) |
| [📱 Phone Number Lookup - Carrier, Line Type & E.164 Validator](https://apify.com/unrivaled_fortress/phone-lookup) | Pay per event (event prices: see Store page) | see Store page (event prices were not in the search payload) | Yes: Apify account + API token | Apify billing (card) | Apify Store (see listing) |
| [Phone Number Validator — Carrier, Location & Time Zone](https://apify.com/automation-lab/phone-number-validator) | Pay per event (event prices: see Store page) | see Store page (event prices were not in the search payload) | Yes: Apify account + API token | Apify billing (card) | Apify Store (see listing) |
| [Phone Number Validator — Bulk Validation, Line Type & Carrier](https://apify.com/zhorex/phone-number-validator) | Pay per event (event prices: see Store page) | see Store page (event prices were not in the search payload) | Yes: Apify account + API token | Apify billing (card) | Apify Store (see listing) |
| [ZeroBounce email validation](https://www.zerobounce.net/email-validation-pricing) | Pay as you go from $39 for 2,000 validations (minimum purchase); 100 free monthly verifications with a business domain | $19.50 per 1,000 validations if derived from the listed $39 / 2,000 pay-as-you-go pack (minimum purchase $39). Product scope (whether a given pack checks the mailbox) is not restated here; see the vendor page. | Yes: account | Card | Vendor site |
| [NeverBounce](https://www.neverbounce.com) | see vendor pricing | see vendor pricing | Yes: account (see vendor site) | see vendor pricing | Vendor site |

## Per 1,000 unit math

FREE-tier primary event “Invoice or receipt PDF” is $0.01. $0.01 × 1,000 = $10.00 per 1,000 such events. Actor start and any non-primary events are extra and are listed in the pricing line above.

## Unified multi-avenue comparator: Apify Store / Apify MCP and FMF Tools MPP / x402

Same publisher family, two ways to buy an overlapping capability. Pick <strong>Apify</strong> if you already use Store billing, datasets and schedules. Pick <strong>FMF Tools MPP / x402</strong> if your agent can pay per call with a wallet and you do not want an Apify account.

- **mpp-utils** `POST /id/iban` — IBAN validator (batch of 100) — $0.001 per call (mpp, x402). Docs: https://mpp-utils.fmf-x402.workers.dev/docs · MCP: https://mpp-utils.fmf-x402.workers.dev/mcp
- **mpp-utils** `POST /id/gs1` — EAN/UPC/GTIN/ISBN check-digit validator — $0.001 per call (mpp, x402). Docs: https://mpp-utils.fmf-x402.workers.dev/docs · MCP: https://mpp-utils.fmf-x402.workers.dev/mcp
- **mpp-utils** `POST /id/card` — Payment card number check (Luhn + brand) — $0.001 per call (mpp, x402). Docs: https://mpp-utils.fmf-x402.workers.dev/docs · MCP: https://mpp-utils.fmf-x402.workers.dev/mcp

## Copy-paste: Apify MCP

Pin this Actor in the official Apify Actors MCP server. Replace `YOUR_APIFY_TOKEN` with an Apify API token. You can also open https://mcp.apify.com?tools=publicrecords/phone-number-validator

```json
{
  "mcpServers": {
    "apify": {
      "command": "npx",
      "args": ["-y", "@apify/actors-mcp-server", "--actors", "publicrecords/phone-number-validator"],
      "env": { "APIFY_TOKEN": "YOUR_APIFY_TOKEN" }
    }
  }
}
```

## Copy-paste: Apify API (curl)

Use the public input schema shown on the Store page. This starts a run and returns dataset items.

```bash
curl -X POST "https://api.apify.com/v2/acts/publicrecords~phone-number-validator/run-sync-get-dataset-items?token=YOUR_APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{ /* use the public input form on the Actor Store page */ }'
```

## Copy-paste: Python apify-client

Install `apify-client` (`pip install apify-client`) and replace `YOUR_APIFY_TOKEN`. Use the public input schema from the Store page.

```python
from apify_client import ApifyClient

client = ApifyClient("YOUR_APIFY_TOKEN")
run = client.actor("publicrecords/phone-number-validator").call(run_input={
    # Use the public input schema shown on the Actor Store page.
}})
for item in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(item)
```

## Copy-paste: n8n HTTP Request

Add an HTTP Request node. Put the Apify token in n8n credentials, not in a shared workflow. Replace `{}` with the public input from the Store page.

```json
{
  "name": "HTTP Request: publicrecords/phone-number-validator",
  "type": "n8n-nodes-base.httpRequest",
  "parameters": {
    "method": "POST",
    "url": "https://api.apify.com/v2/acts/publicrecords~phone-number-validator/run-sync-get-dataset-items",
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

A: Validate and format phone numbers: valid or possible, E.164, country and line type from the numbering plan. Also builds invoice PDFs. Not a live carrier lookup.

**Q: How is it priced, including per 1,000 units?**

A: Pay per event · Invoice or receipt PDF: $0.01 (FREE) / $0.009 (Bronze) / $0.008 (Silver) / $0.007 (Gold+) · Barcode SVG: $0.002 (FREE) / $0.0018 (Bronze) / $0.0016 (Silver) / $0.0014 (Gold+) · Payment URI: $0.001 (FREE) / $0.0009 (Bronze) / $0.0008 (Silver) / $0.0007 (Gold+) · Phone number parsed: $0.001 (FREE) / $0.0009 (Bronze) / $0.0008 (Silver) / $0.0007 (Gold+) · Actor start: $0.001 (FREE) / $0.0009 (Bronze) / $0.0008 (Silver) / $0.0007 (Gold+) (Apify FREE-tier event prices unless a tier is shown; lower on paid Apify tiers where listed) FREE-tier primary event “Invoice or receipt PDF” is $0.01. $0.01 × 1,000 = $10.00 per 1,000 such events. Actor start and any non-primary events are extra and are listed in the pricing line above.

**Q: How do I call it from an MCP client, the Apify API, or n8n?**

A: Use the copy-paste snippets above. MCP pin: `publicrecords/phone-number-validator`. API: `POST https://api.apify.com/v2/acts/publicrecords~phone-number-validator/run-sync-get-dataset-items`. n8n: HTTP Request node to that URL with an Apify token in credentials.

## Sources and licenses

- Store API https://api.apify.com/v2/store?username=publicrecords&limit=100 on 27 November 2026, 10:50 AM America/Toronto.
- Store search on 27 November 2026, 10:51-10:54 AM America/Toronto.
- FMF Tools inventory.json, 27 November 2026, America/Toronto (inventory.json read during this build).
- Related Public Records Actors: [Email Verifier: Bulk Email Validation, MX & Disposable Check](https://geminigeorge22.github.io/publicrecords-comparisons/actors/email-verifier/), [DNS Lookup: Bulk DNS Records, MX, SPF and DMARC Checker](https://geminigeorge22.github.io/publicrecords-comparisons/actors/dns-lookup/)
- Datasets (CC0): https://geminigeorge22.github.io/publicrecords-comparisons/comparisons.jsonl · https://huggingface.co/datasets/Publicrecords/apify-ai-tools-comparisons
- Site templates: MIT. Datasets: CC0 1.0.
