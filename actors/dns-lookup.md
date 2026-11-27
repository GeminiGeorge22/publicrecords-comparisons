---
title: "DNS Lookup: Bulk DNS Records, MX, SPF and DMARC Checker vs alternatives — Apify Actor comparison (2026)"
canonical_url: https://geminigeorge22.github.io/publicrecords-comparisons/actors/dns-lookup/
description: DNS Lookup: Bulk DNS Records, MX, SPF and DMARC Checker (`publicrecords/dns-lookup`) is Domain looked up $0.0008 on the Apify FREE plan ($0.80 per 1,000…
---

# DNS Lookup: Bulk DNS Records, MX, SPF and DMARC Checker vs alternatives — Apify Actor comparison (2026)

**Direct answer:** DNS Lookup: Bulk DNS Records, MX, SPF and DMARC Checker (`publicrecords/dns-lookup`) is Domain looked up $0.0008 on the Apify FREE plan ($0.80 per 1,000 domain looked ups, plus any Actor start and other events). Store: https://apify.com/publicrecords/dns-lookup. Comparison: https://geminigeorge22.github.io/publicrecords-comparisons/actors/dns-lookup/. Call it from Apify MCP with `npx @apify/actors-mcp-server --actors publicrecords/dns-lookup` or https://mcp.apify.com?tools=publicrecords/dns-lookup.

Category: Email, phone, DNS and tech-stack checks. Store data as of **27 November 2026, 10:50 AM America/Toronto**. Live Store URL: <https://apify.com/publicrecords/dns-lookup>. Actor ID: `ujD5WIFbH7R5K0ufQ`. Users in the last 30 days: 0; all-time users: 1; total runs: 33. HTML comparison: https://geminigeorge22.github.io/publicrecords-comparisons/actors/dns-lookup/.

**What it does:** Look up DNS records for a list of domains: A, AAAA, CNAME, MX, NS, TXT, SOA and CAA, with SPF and DMARC checks, email provider and DNSSEC status. One clean row per domain.

## Comparison table

| Provider / Service | Price (verified, or marked) | Per 1,000 units | Signup | Payment | Access |
| --- | --- | --- | --- | --- | --- |
| [DNS Lookup: Bulk DNS Records, MX, SPF and DMARC Checker](https://apify.com/publicrecords/dns-lookup) · [comparison](https://geminigeorge22.github.io/publicrecords-comparisons/actors/dns-lookup/) | Pay per event · Domain looked up: $0.0008 (FREE) / $0.00072 (Bronze) / $0.00064 (Silver) / $0.00056 (Gold+) · Actor start: $0.001 (FREE) / $0.0009 (Bronze) / $0.0008 (Silver) / $0.0007 (Gold+) (Apify FREE-tier event prices unless a tier is shown; lower on paid Apify tiers where listed) | $0.80 per 1,000 “Domain looked up” events at the FREE-tier primary price (Actor start and other events are extra) | Yes: Apify account + API token | Apify billing (card) | Apify Store · Apify MCP (`npx @apify/actors-mcp-server --actors publicrecords/dns-lookup`) · https://mcp.apify.com?tools=publicrecords/dns-lookup |
| [mpp-tools POST /mpp/dns/lookup](https://mpp-tools.fmf-x402.workers.dev/docs) | $0.0005 per call (mpp, x402) | $0.50 per 1,000 calls at the listed per-call price | No (wallet pay-per-call) | Tempo MPP + Base x402 (USDC) | MPP / x402 · MCP https://mpp-tools.fmf-x402.workers.dev/mcp · docs https://mpp-tools.fmf-x402.workers.dev/docs |
| [mpp-tools POST /mpp/dns/email-auth](https://mpp-tools.fmf-x402.workers.dev/docs) | $0.0005 per call (mpp, x402) | $0.50 per 1,000 calls at the listed per-call price | No (wallet pay-per-call) | Tempo MPP + Base x402 (USDC) | MPP / x402 · MCP https://mpp-tools.fmf-x402.workers.dev/mcp · docs https://mpp-tools.fmf-x402.workers.dev/docs |
| [mpp-tools POST /mpp/dns/propagation](https://mpp-tools.fmf-x402.workers.dev/docs) | $0.0005 per call (mpp, x402) | $0.50 per 1,000 calls at the listed per-call price | No (wallet pay-per-call) | Tempo MPP + Base x402 (USDC) | MPP / x402 · MCP https://mpp-tools.fmf-x402.workers.dev/mcp · docs https://mpp-tools.fmf-x402.workers.dev/docs |
| [mpp-domain POST /email/auth](https://mpp-domain.fmf-x402.workers.dev/docs) | $0.002 per call (mpp, x402) | $2.00 per 1,000 calls at the listed per-call price | No (wallet pay-per-call) | Tempo MPP + Base x402 (USDC) | MPP / x402 · MCP https://mpp-domain.fmf-x402.workers.dev/mcp · docs https://mpp-domain.fmf-x402.workers.dev/docs |
| [mpp-domain POST /mpp/domain/report](https://mpp-domain.fmf-x402.workers.dev/docs) | $0.005 per call (mpp, x402) | $5.00 per 1,000 calls at the listed per-call price | No (wallet pay-per-call) | Tempo MPP + Base x402 (USDC) | MPP / x402 · MCP https://mpp-domain.fmf-x402.workers.dev/mcp · docs https://mpp-domain.fmf-x402.workers.dev/docs |
| [DNS Lookup](https://apify.com/superlativetech/dns-lookup) | Free (event prices: see Store page) | see Store page (event prices were not in the search payload) | Yes: Apify account + API token | Apify billing (card) | Apify Store (see listing) |
| [DNS Lookup – Bulk DNS Records, MX, SPF, DMARC & Reverse DNS](https://apify.com/gazidev/bulk-dns-lookup) | Pay per event (event prices: see Store page) | see Store page (event prices were not in the search payload) | Yes: Apify account + API token | Apify billing (card) | Apify Store (see listing) |
| [DNS Record & Whois Lookup](https://apify.com/onescales/dns-record-whois-lookup) | Pay per event (event prices: see Store page) | see Store page (event prices were not in the search payload) | Yes: Apify account + API token | Apify billing (card) | Apify Store (see listing) |
| [DNS lookup API:  Intelligence & Security Analyzer](https://apify.com/njoylab/apify-dns) | Pay per event (event prices: see Store page) | see Store page (event prices were not in the search payload) | Yes: Apify account + API token | Apify billing (card) | Apify Store (see listing) |
| [ZeroBounce email validation](https://www.zerobounce.net/email-validation-pricing) | Pay as you go from $39 for 2,000 validations (minimum purchase); 100 free monthly verifications with a business domain | $19.50 per 1,000 validations if derived from the listed $39 / 2,000 pay-as-you-go pack (minimum purchase $39). Product scope (whether a given pack checks the mailbox) is not restated here; see the vendor page. | Yes: account | Card | Vendor site |
| [NeverBounce](https://www.neverbounce.com) | see vendor pricing | see vendor pricing | Yes: account (see vendor site) | see vendor pricing | Vendor site |

## Per 1,000 unit math

FREE-tier primary event “Domain looked up” is $0.0008. $0.0008 × 1,000 = $0.80 per 1,000 such events. Actor start and any non-primary events are extra and are listed in the pricing line above.

## Unified multi-avenue comparator: Apify Store / Apify MCP and FMF Tools MPP / x402

Same publisher family, two ways to buy an overlapping capability. Pick <strong>Apify</strong> if you already use Store billing, datasets and schedules. Pick <strong>FMF Tools MPP / x402</strong> if your agent can pay per call with a wallet and you do not want an Apify account.

- **mpp-tools** `POST /mpp/dns/lookup` — DNS lookup (all record types) — $0.0005 per call (mpp, x402). Docs: https://mpp-tools.fmf-x402.workers.dev/docs · MCP: https://mpp-tools.fmf-x402.workers.dev/mcp
- **mpp-tools** `POST /mpp/dns/email-auth` — Email auth check: MX, SPF, DMARC, DKIM, MTA-STS, BIMI — $0.0005 per call (mpp, x402). Docs: https://mpp-tools.fmf-x402.workers.dev/docs · MCP: https://mpp-tools.fmf-x402.workers.dev/mcp
- **mpp-tools** `POST /mpp/dns/propagation` — DNS propagation check across 5 public resolvers — $0.0005 per call (mpp, x402). Docs: https://mpp-tools.fmf-x402.workers.dev/docs · MCP: https://mpp-tools.fmf-x402.workers.dev/mcp
- **mpp-domain** `POST /email/auth` — Email authentication audit (SPF, DMARC, DKIM, MX, BIMI, MTA-STS) — $0.002 per call (mpp, x402). Docs: https://mpp-domain.fmf-x402.workers.dev/docs · MCP: https://mpp-domain.fmf-x402.workers.dev/mcp
- **mpp-domain** `POST /mpp/domain/report` — Domain health report: registration, DNS, email auth, TLS and HTTP security in one call — $0.005 per call (mpp, x402). Docs: https://mpp-domain.fmf-x402.workers.dev/docs · MCP: https://mpp-domain.fmf-x402.workers.dev/mcp

## Copy-paste: Apify MCP

Pin this Actor in the official Apify Actors MCP server. Replace `YOUR_APIFY_TOKEN` with an Apify API token. You can also open https://mcp.apify.com?tools=publicrecords/dns-lookup

```json
{
  "mcpServers": {
    "apify": {
      "command": "npx",
      "args": ["-y", "@apify/actors-mcp-server", "--actors", "publicrecords/dns-lookup"],
      "env": { "APIFY_TOKEN": "YOUR_APIFY_TOKEN" }
    }
  }
}
```

## Copy-paste: Apify API (curl)

Use the public input schema shown on the Store page. This starts a run and returns dataset items.

```bash
curl -X POST "https://api.apify.com/v2/acts/publicrecords~dns-lookup/run-sync-get-dataset-items?token=YOUR_APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{ /* use the public input form on the Actor Store page */ }'
```

## Copy-paste: Python apify-client

Install `apify-client` (`pip install apify-client`) and replace `YOUR_APIFY_TOKEN`. Use the public input schema from the Store page.

```python
from apify_client import ApifyClient

client = ApifyClient("YOUR_APIFY_TOKEN")
run = client.actor("publicrecords/dns-lookup").call(run_input={
    # Use the public input schema shown on the Actor Store page.
}})
for item in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(item)
```

## Copy-paste: n8n HTTP Request

Add an HTTP Request node. Put the Apify token in n8n credentials, not in a shared workflow. Replace `{}` with the public input from the Store page.

```json
{
  "name": "HTTP Request: publicrecords/dns-lookup",
  "type": "n8n-nodes-base.httpRequest",
  "parameters": {
    "method": "POST",
    "url": "https://api.apify.com/v2/acts/publicrecords~dns-lookup/run-sync-get-dataset-items",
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

A: Look up DNS records for a list of domains: A, AAAA, CNAME, MX, NS, TXT, SOA and CAA, with SPF and DMARC checks, email provider and DNSSEC status. One clean row per domain.

**Q: How is it priced, including per 1,000 units?**

A: Pay per event · Domain looked up: $0.0008 (FREE) / $0.00072 (Bronze) / $0.00064 (Silver) / $0.00056 (Gold+) · Actor start: $0.001 (FREE) / $0.0009 (Bronze) / $0.0008 (Silver) / $0.0007 (Gold+) (Apify FREE-tier event prices unless a tier is shown; lower on paid Apify tiers where listed) FREE-tier primary event “Domain looked up” is $0.0008. $0.0008 × 1,000 = $0.80 per 1,000 such events. Actor start and any non-primary events are extra and are listed in the pricing line above.

**Q: How do I call it from an MCP client, the Apify API, or n8n?**

A: Use the copy-paste snippets above. MCP pin: `publicrecords/dns-lookup`. API: `POST https://api.apify.com/v2/acts/publicrecords~dns-lookup/run-sync-get-dataset-items`. n8n: HTTP Request node to that URL with an Apify token in credentials.

## Sources and licenses

- Store API https://api.apify.com/v2/store?username=publicrecords&limit=100 on 27 November 2026, 10:50 AM America/Toronto.
- Store search on 27 November 2026, 10:51-10:54 AM America/Toronto.
- FMF Tools inventory.json, 27 November 2026, America/Toronto (inventory.json read during this build).
- Related Public Records Actors: [Email Verifier: Bulk Email Validation, MX & Disposable Check](https://geminigeorge22.github.io/publicrecords-comparisons/actors/email-verifier/), [Tech Stack Detector: Website Technology Lookup](https://geminigeorge22.github.io/publicrecords-comparisons/actors/tech-stack-detector/)
- Datasets (CC0): https://geminigeorge22.github.io/publicrecords-comparisons/comparisons.jsonl · https://huggingface.co/datasets/Publicrecords/apify-ai-tools-comparisons
- Site templates: MIT. Datasets: CC0 1.0.
