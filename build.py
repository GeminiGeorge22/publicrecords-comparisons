#!/usr/bin/env python3
"""Build the Public Records comparison site from live Store + inventory snapshots.

Site templates: MIT (see LICENSE).
Datasets under data/: CC0 1.0 (see DATA-LICENSE).
Rebuild: python3 build.py
"""
from __future__ import annotations

import csv
import html
import json
import re
import xml.etree.ElementTree as ET
from collections import OrderedDict
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SOURCE = ROOT / "data" / "source"
BASE = "https://geminigeorge22.github.io/publicrecords-comparisons"
STORE_FETCHED = "2026-11-27T10:50:39-05:00"
STORE_FETCHED_LABEL = "27 November 2026, 10:50 AM America/Toronto"
SEARCH_FETCHED_LABEL = "27 November 2026, 10:51-10:54 AM America/Toronto"
INVENTORY_FETCHED_LABEL = "27 November 2026, America/Toronto (inventory.json read during this build)"
STORE_API = "https://api.apify.com/v2/store?username=publicrecords&limit=100"
SEARCH_API = "https://api.apify.com/v2/store?search=<query>&limit=10"

SEARCH_QUERIES = {
    "etsy-search-scraper": ["etsy scraper", "etsy search"],
    "etsy-shop-velocity": ["etsy shop", "etsy sales tracker"],
    "sports-odds-api": ["sports odds", "betting odds"],
    "company-social-profile-finder": ["linkedin company url", "company social profile"],
    "legistar-meetings-scraper": ["legistar", "city council meetings"],
    "eu-ted-notices-scraper": ["ted tenders", "eu procurement"],
    "govcon-opportunity-feed": ["sam.gov", "government contracts"],
    "grants-gov-scraper": ["grants.gov", "federal grants"],
    "usaspending-awards-scraper": ["usaspending", "federal awards"],
    "uk-find-a-tender-scraper": ["uk tender", "find a tender"],
    "ashby-jobs-scraper": ["ashby jobs", "ashby job board"],
    "lever-jobs-scraper": ["lever jobs", "lever job board"],
    "spotify-play-count-scraper": ["spotify play count", "spotify monthly listeners"],
    "google-ads-transparency-scraper": ["google ads transparency", "competitor ads"],
    "calibration-ledger": ["forecast calibration", "prediction accuracy"],
    "greenhouse-jobs-scraper": ["greenhouse jobs", "greenhouse job board"],
    "smartrecruiters-jobs-scraper": ["smartrecruiters jobs", "smartrecruiters job board"],
    "tech-stack-detector": ["tech stack detector", "website technology lookup"],
    "url-to-markdown": ["url to markdown", "website to markdown"],
    "pdf-docx-to-markdown": ["pdf to markdown", "pdf text extractor"],
    "js-page-to-markdown": ["javascript render markdown", "js page scraper markdown"],
    "phone-number-validator": [
        "phone number validator",
        "phone number validation",
        "e.164 phone validator",
        "phone number format validator",
        "libphonenumber",
    ],
    "audio-file-transcriber": ["audio transcriber", "whisper speech to text"],
    "wikipedia-search": ["wikipedia search", "wikipedia api"],
    "tennis-scores-api": ["tennis scores", "atp wta scores"],
    "email-verifier": ["email verifier", "email validation mx"],
    "crossref-papers-doi-lookup": ["crossref doi", "academic paper search"],
    "dns-lookup": ["dns lookup", "mx spf dmarc"],
}

# Hand-picked 2-4 competitors per Actor, resolved against live search results only.
# Empty list = no like-for-like Store comparable was present in the search results.
CURATED = {
    "etsy-search-scraper": [
        ("epctex", "etsy-scraper"),
        ("axlymxp", "etsy-scraper"),
        ("devcake", "etsy-search-scraper"),
        ("getdataforme", "etsy-product-search-scraper"),
    ],
    "etsy-shop-velocity": [
        ("getdataforme", "etsy-shop-details-scraper"),
        ("epicscrapers", "etsy-shop-scraper"),
        ("axlymxp", "etsy-shop-scraper"),
        ("yumitori", "etsy-shop-finder"),
    ],
    "sports-odds-api": [
        ("zhorex", "sports-odds-aggregator"),
        ("seemuapps", "sports-odds-scraper"),
        ("sports-odds-lab", "nba-nfl-mlb-nhl-odds"),
        ("scrapesage", "sports-betting-odds-scraper"),
    ],
    "company-social-profile-finder": [
        ("anchor", "LinkedIn-company-url-finder"),
        ("s-r", "free-linkedin-company-finder---linkedin-address-from-any-site"),
        ("seemuapps", "social-profile-finder"),
        ("xtech", "social-media-finder-pro"),
    ],
    "legistar-meetings-scraper": [
        ("jungle_synthesizer", "municipal-council-minutes-agenda-scraper"),
        ("gazidev", "council-agenda-monitor"),
        ("opendatalabs", "legistar-agenda-monitor"),
        ("catalyst-labs", "city-council-meeting-transcripts"),
    ],
    "eu-ted-notices-scraper": [
        ("foxlabs", "ted-tenders"),
        ("dltik", "ted-europa-scraper"),
        ("scrapers_lat", "eu-ted-tenders-scraper"),
        ("nexgendata", "eu-ted-tender-monitor"),
    ],
    "govcon-opportunity-feed": [
        ("automation-lab", "samgov-government-contracts-scraper"),
        ("scrapesage", "sam-gov-scraper"),
        ("jungle_synthesizer", "samgov-scraper"),
        ("parseforge", "us-gov-contract-watch-scraper"),
    ],
    "grants-gov-scraper": [
        ("hridayrungta", "grants-gov-scraper"),
        ("solidcode", "grants-gov-scraper"),
        ("alizarin_refrigerator-owner", "grants-gov-api---federal-grant-opportunities"),
        ("moving_beacon-owner1", "grants-gov-opportunity-scraper"),
    ],
    "usaspending-awards-scraper": [
        ("parseforge", "usaspending-scraper"),
        ("ryanclinton", "usaspending-search"),
        ("benthepythondev", "usaspending-contracts-intelligence"),
        ("pink_comic", "usaspending-federal-spending-search"),
    ],
    "uk-find-a-tender-scraper": [
        ("neverempty", "uk-tenders-scraper"),
        ("ciel_labs", "uk-government-tenders-contracts-finder"),
        ("lofomachines", "public-tenders-scraper"),
        ("logiover", "global-public-tenders-scraper"),
    ],
    "ashby-jobs-scraper": [
        ("fantastic-jobs", "ashby-jobs-api"),
        ("johnvc", "ashby-job-board-scraper"),
        ("jobo.world", "ashby-jobs-scraper-api"),
        ("lergassy", "ashby-jobs-scraper"),
    ],
    "lever-jobs-scraper": [
        ("jobo.world", "lever-jobs-scraper-api"),
        ("benthepythondev", "lever-jobs-scraper"),
        ("lergassy", "lever-jobs-scraper"),
        ("memo23", "lever-jobs-scraper"),
    ],
    "spotify-play-count-scraper": [
        ("beatanalytics", "spotify-play-count-scraper"),
        ("augeas", "spotify-monthly-listeners"),
        ("scrapestorm", "spotify-artist-monthly-listeners-contact-info-scraper"),
        ("khadinakbar", "spotify-monthly-listeners-scraper"),
    ],
    "google-ads-transparency-scraper": [
        ("scrapesage", "google-ads-transparency-scraper"),
        ("silva95gustavo", "google-ads-scraper"),
        ("memo23", "google-ad-transparency-scraper-cheerio"),
        ("s-r", "google-ads-transparency"),
    ],
    "calibration-ledger": [],
    "greenhouse-jobs-scraper": [
        ("fantastic-jobs", "greenhouse-jobs-api"),
        ("jobo.world", "greenhouse-jobs-scraper-api"),
        ("johnvc", "greenhouse-job-board-api"),
        ("benthepythondev", "greenhouse-jobs-scraper"),
    ],
    "smartrecruiters-jobs-scraper": [
        ("jobo.world", "smartrecruiters-jobs-scraper-api"),
        ("memo23", "smartrecruiters-scraper"),
        ("freshactors", "smartrecruiters-jobs-scraper"),
    ],
    "tech-stack-detector": [
        ("automation-lab", "tech-stack-detector"),
        ("scrapemint", "website-tech-stack-detector"),
        ("nexgendata", "wappalyzer-replacement"),
        ("misterkhan", "website-tech-stack-scanner"),
    ],
    "url-to-markdown": [
        ("apify", "url-to-markdown"),
        ("extremescrapes", "webpage-to-markdown"),
        ("s3nafps", "ai-ready-webpage-extractor"),
        ("swarmgarden", "website-to-markdown"),
    ],
    "pdf-docx-to-markdown": [
        ("gochujang", "pdf-text-extractor"),
        ("actorzlab", "docling-pdf-converter"),
        ("memo23", "pdf-text-extractor"),
        ("amanatools", "pdf-ocr-extractor"),
    ],
    "js-page-to-markdown": [
        ("apify", "website-content-crawler"),
        ("apify", "rag-web-browser"),
        ("shelvick", "smart-page-fetcher"),
        ("parseforge", "website-content-crawler"),
    ],
    "phone-number-validator": [
        ("pink_comic", "phone-number-validation"),
        ("unrivaled_fortress", "phone-lookup"),
        ("automation-lab", "phone-number-validator"),
        ("zhorex", "phone-number-validator"),
    ],
    "audio-file-transcriber": [
        ("memo23", "video-audio-transcriber"),
        ("kaz_kakyo", "audio-transcriber"),
        ("tidytools", "audio-transcriber"),
        ("parseforge", "audio-transcriber"),
    ],
    "wikipedia-search": [
        ("pepeschuster", "wikipedia-search-scraper"),
        ("automation-lab", "wikipedia-scraper"),
        ("oblanceolate_mandola", "wikipedia-search"),
        ("fatihtahta", "wikipedia-scraper"),
    ],
    "tennis-scores-api": [
        ("getascraper", "tennis-live-scores-scraper"),
        ("extractify-labs", "flashscore-tennis-matches"),
        ("incognito_mode", "sofascore-tennis-scraper"),
        ("poetsc", "tennis-results"),
    ],
    "email-verifier": [
        ("michael.g", "email-verifier-validator"),
        ("bounceverify", "bounceverify-email-verifier"),
        ("corner_cutter", "clean-email-verifier"),
        ("clearpath", "email-validation-api"),
    ],
    "crossref-papers-doi-lookup": [
        ("themineworks", "crossref-scholarly-metadata"),
        ("ryanclinton", "crossref-paper-search"),
        ("thirdwatch", "crossref-doi-scraper"),
        ("hipersoft", "crossref-scraper"),
    ],
    "dns-lookup": [
        ("superlativetech", "dns-lookup"),
        ("gazidev", "bulk-dns-lookup"),
        ("onescales", "dns-record-whois-lookup"),
        ("njoylab", "apify-dns"),
    ],
}

GROUPS = OrderedDict([
    ("Etsy and ecommerce", ["etsy-search-scraper", "etsy-shop-velocity"]),
    ("Sports", ["sports-odds-api", "tennis-scores-api"]),
    ("Government and public records", [
        "govcon-opportunity-feed", "grants-gov-scraper", "usaspending-awards-scraper",
        "eu-ted-notices-scraper", "uk-find-a-tender-scraper", "legistar-meetings-scraper",
    ]),
    ("Job boards", [
        "ashby-jobs-scraper", "lever-jobs-scraper",
        "greenhouse-jobs-scraper", "smartrecruiters-jobs-scraper",
    ]),
    ("Company and web intelligence", [
        "company-social-profile-finder", "tech-stack-detector", "google-ads-transparency-scraper",
    ]),
    ("Documents and web to Markdown", [
        "url-to-markdown", "pdf-docx-to-markdown", "js-page-to-markdown",
    ]),
    ("Validation and DNS", ["email-verifier", "dns-lookup", "phone-number-validator"]),
    ("Research and reference", [
        "wikipedia-search", "crossref-papers-doi-lookup", "calibration-ledger",
    ]),
    ("Media", ["audio-file-transcriber", "spotify-play-count-scraper"]),
])

SIBLINGS = {
    "etsy-search-scraper": ["etsy-shop-velocity"],
    "etsy-shop-velocity": ["etsy-search-scraper"],
    "sports-odds-api": ["tennis-scores-api"],
    "tennis-scores-api": ["sports-odds-api"],
    "govcon-opportunity-feed": ["grants-gov-scraper", "usaspending-awards-scraper"],
    "grants-gov-scraper": ["govcon-opportunity-feed", "usaspending-awards-scraper"],
    "usaspending-awards-scraper": ["govcon-opportunity-feed", "grants-gov-scraper"],
    "eu-ted-notices-scraper": ["uk-find-a-tender-scraper", "govcon-opportunity-feed"],
    "uk-find-a-tender-scraper": ["eu-ted-notices-scraper", "govcon-opportunity-feed"],
    "legistar-meetings-scraper": ["govcon-opportunity-feed", "uk-find-a-tender-scraper"],
    "ashby-jobs-scraper": ["lever-jobs-scraper", "greenhouse-jobs-scraper", "smartrecruiters-jobs-scraper"],
    "lever-jobs-scraper": ["ashby-jobs-scraper", "greenhouse-jobs-scraper", "smartrecruiters-jobs-scraper"],
    "greenhouse-jobs-scraper": ["ashby-jobs-scraper", "lever-jobs-scraper", "smartrecruiters-jobs-scraper"],
    "smartrecruiters-jobs-scraper": ["ashby-jobs-scraper", "lever-jobs-scraper", "greenhouse-jobs-scraper"],
    "company-social-profile-finder": ["tech-stack-detector"],
    "tech-stack-detector": ["company-social-profile-finder", "dns-lookup"],
    "google-ads-transparency-scraper": ["company-social-profile-finder", "tech-stack-detector"],
    "url-to-markdown": ["js-page-to-markdown", "pdf-docx-to-markdown"],
    "pdf-docx-to-markdown": ["url-to-markdown", "js-page-to-markdown"],
    "js-page-to-markdown": ["url-to-markdown", "pdf-docx-to-markdown"],
    "email-verifier": ["dns-lookup", "phone-number-validator"],
    "dns-lookup": ["email-verifier", "tech-stack-detector"],
    "phone-number-validator": ["email-verifier", "dns-lookup"],
    "wikipedia-search": ["crossref-papers-doi-lookup"],
    "crossref-papers-doi-lookup": ["wikipedia-search"],
    "calibration-ledger": ["wikipedia-search", "crossref-papers-doi-lookup"],
    "audio-file-transcriber": ["pdf-docx-to-markdown"],
    "spotify-play-count-scraper": ["audio-file-transcriber"],
}

MPP_MAP = {
    "etsy-shop-velocity": {
        "keys": ["etsy-movers"],
        "endpoints": {"etsy-movers": ["/etsy/movers/today"]},
        "blurb": (
            "Two avenues for Etsy shop movement. The Apify Actor returns a dated sales-velocity "
            "row for each shop you name from that shop's public sales counter (pay per shop row). "
            "The FMF Tools Etsy Movers endpoint returns today's ranking of the fastest-growing "
            "shops from the FMF Tools Etsy Pulse panel, with no input, paid per call via MPP or x402."
        ),
    },
    "url-to-markdown": {
        "keys": ["fmf-read", "mpp-agent-data"],
        "endpoints": {
            "fmf-read": ["/mpp/read"],
            "mpp-agent-data": ["/mpp/web/scrape"],
        },
        "blurb": (
            "Two avenues for turning a web page into Markdown. The Apify Actor converts a URL "
            "over plain HTTP (no browser) into LLM-ready Markdown, billed on Apify pay-per-event. "
            "FMF Tools Read and the FMF Tools Web scrape endpoint offer pay-per-call MPP / x402 "
            "access with no Apify account."
        ),
    },
    "pdf-docx-to-markdown": {
        "keys": ["mpp-docs", "fmf-read"],
        "endpoints": {
            "mpp-docs": ["/mpp/pdf/markdown", "/mpp/docx/markdown", "/mpp/doc/markdown", "/mpp/image/ocr", "/mpp/text/chunk"],
            "fmf-read": ["/mpp/read"],
        },
        "blurb": (
            "Two avenues for document-to-Markdown. The Apify Actor converts PDF and Word files, "
            "with OCR for scanned pages and RAG-ready chunks, billed on Apify pay-per-event. "
            "FMF Tools Doc Tools and FMF Tools Read offer pay-per-call MPP / x402 endpoints for "
            "PDF, DOCX and page-or-PDF Markdown."
        ),
    },
    "js-page-to-markdown": {
        "keys": ["mpp-browser"],
        "endpoints": {
            "mpp-browser": ["/mpp/browser/render", "/mpp/browser/screenshot"],
        },
        "blurb": (
            "Two avenues for JavaScript-rendered pages. The Apify Actor renders a page in "
            "Chromium and returns Markdown plus an optional screenshot, billed on Apify "
            "pay-per-event. FMF Tools Browser offers pay-per-call MPP render and screenshot "
            "endpoints with no Apify account."
        ),
    },
    "audio-file-transcriber": {
        "keys": ["mpp-stt", "mpp-docs"],
        "endpoints": {
            "mpp-stt": ["/deepgram/transcribe", "/v1/listen"],
            "mpp-docs": ["/mpp/audio/transcribe", "/mpp/audio/transcribe-long"],
        },
        "blurb": (
            "Two avenues for speech-to-text. The Apify Actor transcribes audio or video files "
            "to text with timestamps and SRT/VTT, billed per audio minute on Apify. FMF Tools STT "
            "and FMF Tools Doc Tools offer pay-per-call MPP / x402 transcription endpoints."
        ),
    },
    "email-verifier": {
        "keys": ["mpp-domain", "mpp-tools"],
        "endpoints": {
            "mpp-domain": ["/email/auth", "/mpp/domain/report"],
            "mpp-tools": ["/mpp/email/verify", "/mpp/dns/email-auth"],
        },
        "blurb": (
            "Two avenues for email-domain checks. The Apify Actor is a bulk domain, MX, and "
            "disposable-domain check (plus syntax, role accounts, SPF/DMARC and typo fixes). "
            "It does not send mail and it does not check the mailbox. FMF Tools Domain and FMF Tools "
            "Utilities offer pay-per-call MPP / x402 endpoints for email authentication audits "
            "and no-send email verification."
        ),
    },
    "dns-lookup": {
        "keys": ["mpp-tools", "mpp-domain"],
        "endpoints": {
            "mpp-tools": ["/mpp/dns/lookup", "/mpp/dns/email-auth", "/mpp/dns/propagation"],
            "mpp-domain": ["/email/auth", "/mpp/domain/report"],
        },
        "blurb": (
            "Two avenues for DNS and email-auth records. The Apify Actor looks up A, AAAA, CNAME, "
            "MX, NS, TXT, SOA and CAA for a list of domains, with SPF and DMARC checks, billed "
            "per domain on Apify. FMF Tools Utilities and FMF Tools Domain offer pay-per-call "
            "MPP / x402 DNS and email-authentication endpoints."
        ),
    },
    "tech-stack-detector": {
        "keys": ["mpp-domain"],
        "endpoints": {
            "mpp-domain": ["/mpp/domain/report", "/http/security-headers"],
        },
        "blurb": (
            "Two avenues for website diagnostics. The Apify Actor reports the technologies a "
            "site is built with (CMS, ecommerce, frameworks, analytics, ad pixels, CDN, hosting, "
            "payments and email provider) with evidence for every match, billed per site on Apify. "
            "FMF Tools Domain offers pay-per-call MPP / x402 domain health, TLS and HTTP security "
            "header checks. inventory.json does not list a technology-stack detector on mpp-domain; "
            "the overlapping FMF service is domain and web checks."
        ),
    },
    "crossref-papers-doi-lookup": {
        "keys": ["mpp-research"],
        "endpoints": {
            "mpp-research": ["/mpp/papers/search", "/mpp/papers/doi"],
        },
        "blurb": (
            "Two avenues for scholarly papers and DOIs. The Apify Actor searches Crossref or "
            "looks up DOIs and returns title, authors with ORCID, journal, date, citation counts, "
            "funders, licences and retraction flags, billed per paper on Apify. FMF Tools Research "
            "offers pay-per-call MPP paper search and DOI metadata endpoints."
        ),
    },
    "wikipedia-search": {
        "keys": ["mpp-agent-data"],
        "endpoints": {
            "mpp-agent-data": ["/mpp/wiki/search", "/mpp/fx/rates", "/mpp/rates/treasury"],
        },
        "blurb": (
            "Two avenues for Wikipedia extracts and public reference series. The Apify Actor "
            "searches Wikipedia, fetches ECB euro foreign-exchange reference rates, or reads the "
            "U.S. Treasury par yield curve, billed per row on Apify. FMF Tools Web & Data offers "
            "pay-per-call MPP / x402 endpoints for Wikipedia search, ECB FX rates and Treasury yields."
        ),
    },
    "phone-number-validator": {
        "keys": ["mpp-utils"],
        "endpoints": {
            "mpp-utils": ["/id/iban", "/id/gs1", "/id/card"],
        },
        "blurb": (
            "Two avenues for identifier and format checks. The Apify Actor validates and formats "
            "phone numbers (valid or possible, E.164, country and line type from the numbering plan). "
            "It is not a live carrier lookup. FMF Tools Utils is a pay-per-call MPP / x402 utility "
            "service for other identifiers and formats (IBAN, GS1, payment-card Luhn checks, and more). "
            "inventory.json does not list a phone-number endpoint on mpp-utils."
        ),
    },
}


def money(value) -> str:
    if value is None:
        return ""
    n = float(value)
    s = f"{n:.6f}".rstrip("0").rstrip(".")
    if "." in s:
        left, right = s.split(".", 1)
        if len(right) < 2:
            right = right.ljust(2, "0")
        s = f"{left}.{right}"
    else:
        s = f"{s}.00"
    return f"${s}"


def esc(text) -> str:
    return html.escape("" if text is None else str(text), quote=True)


def one_line(text: str, limit: int = 220) -> str:
    t = re.sub(r"\s+", " ", (text or "")).strip()
    if len(t) <= limit:
        return t
    cut = t[: limit - 1].rsplit(" ", 1)[0]
    return cut + "\u2026"


def actor_description(actor: dict) -> str:
    name = actor["name"]
    if name == "email-verifier":
        return (
            "Bulk email verifier: a domain, MX, and disposable-domain check for a list of "
            "email addresses, plus syntax, role accounts, SPF/DMARC and typo fixes, with a "
            "verdict per email. It does not send mail and it does not check the mailbox."
        )
    return (actor.get("description") or "").strip()


def meta_description(actor: dict) -> str:
    return one_line(actor_description(actor), 158)


def pricing_events(cpi: dict) -> list:
    ppe = ((cpi or {}).get("pricingPerEvent") or {}).get("actorChargeEvents") or {}
    events = []
    for key, ev in ppe.items():
        tiers = ev.get("eventTieredPricingUsd") or {}
        tier_prices = {t: tiers[t]["tieredEventPriceUsd"] for t in tiers}
        events.append({
            "key": key,
            "title": ev.get("eventTitle") or key,
            "primary": bool(ev.get("isPrimaryEvent")),
            "price": ev.get("eventPriceUsd"),
            "tiers": tier_prices,
        })
    events.sort(key=lambda e: (not e["primary"], e["key"]))
    return events


def pricing_model_label(model) -> str:
    return {
        "PAY_PER_EVENT": "Pay per event",
        "PRICE_PER_DATASET_ITEM": "Pay per dataset item",
        "PRICE_PER_USAGE": "Pay per usage (compute)",
        "FLAT_PRICE_PER_MONTH": "Flat monthly",
        "FREE": "Free",
    }.get(model or "", model or "Not listed")


def format_event_price(ev: dict) -> str:
    if ev["tiers"]:
        order = ["FREE", "BRONZE", "SILVER", "GOLD", "PLATINUM", "DIAMOND"]
        present = [t for t in order if t in ev["tiers"]]
        parts = []
        i = 0
        while i < len(present):
            t = present[i]
            price = ev["tiers"][t]
            run = [t]
            while i + 1 < len(present) and ev["tiers"][present[i + 1]] == price:
                i += 1
                run.append(present[i])
            if len(run) == 1:
                label = t.title() if t != "FREE" else "FREE"
            else:
                if run[0] == "GOLD" and set(run) >= {"GOLD", "PLATINUM", "DIAMOND"} and len(run) >= 3:
                    label = "Gold+"
                elif run[0] == "FREE":
                    label = "FREE+"
                else:
                    label = f"{run[0].title()}-{run[-1].title()}"
            parts.append(f"{money(price)} ({label})")
            i += 1
        return " / ".join(parts)
    if ev["price"] is not None:
        return money(ev["price"])
    return "See Store page"


def primary_free_price(events: list):
    for ev in events:
        if ev["primary"]:
            if ev["tiers"] and "FREE" in ev["tiers"]:
                return ev["tiers"]["FREE"], ev["title"]
            if ev["price"] is not None:
                return ev["price"], ev["title"]
    return None, None


def index_by_user_name(searches: dict, slug: str) -> dict:
    found = {}
    for _q, items in (searches.get(slug) or {}).items():
        for it in items:
            key = (it.get("username"), it.get("name"))
            if key[0] and key[1] and key not in found:
                found[key] = it
    return found


def resolve_competitors(slug: str, searches: dict):
    found = index_by_user_name(searches, slug)
    rows = []
    missing = []
    for user, name in CURATED.get(slug, []):
        rec = found.get((user, name))
        if not rec:
            rec = next((v for (u, n), v in found.items() if u == user and n.lower() == name.lower()), None)
        if not rec:
            missing.append(f"{user}/{name}")
            continue
        if rec.get("username") == "publicrecords":
            continue
        rows.append(rec)
    return rows, missing


def load_sources():
    actors = json.loads((SOURCE / "publicrecords-store-28.json").read_text())
    searches = json.loads((SOURCE / "store-searches.json").read_text())
    fmf = json.loads((SOURCE / "fmf-overlap.json").read_text())
    by_name = {a["name"]: a for a in actors}
    if len(actors) != 28:
        raise SystemExit(f"Expected 28 Actors, got {len(actors)}")
    return actors, by_name, searches, fmf


def page_url(slug=None) -> str:
    if slug is None:
        return BASE + "/"
    return f"{BASE}/actors/{slug}/"


def css_href(kind: str) -> str:
    return "assets/style.css" if kind == "index" else "../../assets/style.css"
def nav(kind: str) -> str:
    prefix = "" if kind == "index" else "../../"
    return (
        "<header>\n"
        f'  <a class="brand" href="{prefix}index.html">Public Records - Actor comparisons</a>\n'
        "  <nav>\n"
        f'    <a href="{prefix}index.html">All Actors</a>\n'
        f'    <a href="{prefix}llms.txt">llms.txt</a>\n'
        f'    <a href="{prefix}data/comparisons.jsonl">JSONL</a>\n'
        f'    <a href="{prefix}data/comparisons.csv">CSV</a>\n'
        '    <a href="https://apify.com/publicrecords">Apify Store</a>\n'
        "  </nav>\n"
        "</header>"
    )


def footer(kind: str = "index") -> str:
    prefix = "" if kind == "index" else "../../"
    return (
        "<footer>\n"
        f"  <p>Prices, user counts, titles and Store URLs were read from "
        f'<a href="{esc(STORE_API)}">{esc(STORE_API)}</a> on {esc(STORE_FETCHED_LABEL)}. '
        f"Competitor rows were read from live Store search ({esc(SEARCH_API)}) on "
        f"{esc(SEARCH_FETCHED_LABEL)}. FMF Tools MPP / x402 URLs and prices were read from "
        f"inventory.json ({esc(INVENTORY_FETCHED_LABEL)}). No prices, user counts or citations "
        "on these pages were invented.</p>\n"
        f'  <p>Site templates are <a href="{prefix}LICENSE">MIT</a>. Comparison datasets are '
        f'<a href="{prefix}DATA-LICENSE">CC0 1.0</a>. Public Records on the '
        '<a href="https://apify.com/publicrecords">Apify Store</a> · '
        '<a href="https://github.com/GeminiGeorge22/publicrecords-mcp">publicrecords-mcp</a>.</p>\n'
        "</footer>"
    )


def mcp_snippet(slug: str) -> str:
    return (
        "{\n"
        '  "mcpServers": {\n'
        '    "apify": {\n'
        '      "command": "npx",\n'
        '      "args": [\n'
        '        "-y",\n'
        '        "@apify/actors-mcp-server",\n'
        '        "--actors",\n'
        f'        "publicrecords/{slug}"\n'
        "      ],\n"
        '      "env": {\n'
        '        "APIFY_TOKEN": "YOUR_APIFY_TOKEN"\n'
        "      }\n"
        "    }\n"
        "  }\n"
        "}"
    )


def api_snippet(slug: str) -> str:
    return (
        f'curl -X POST "https://api.apify.com/v2/acts/publicrecords~{slug}/run-sync-get-dataset-items?token=YOUR_APIFY_TOKEN" \\\n'
        '  -H "Content-Type: application/json" \\\n'
        "  -d '{ /* use the public input form on the Actor Store page */ }'\n"
    )


def endpoint_rows(fmf: dict, keys_endpoints: dict) -> list:
    rows = []
    for key, paths in keys_endpoints.items():
        svc = fmf[key]
        by_path = {p["path"]: p for p in svc.get("paid") or []}
        server = (svc.get("servers") or [None])[0]
        for path in paths:
            p = by_path.get(path)
            if not p:
                continue
            rows.append({
                "key": key,
                "title": svc.get("title"),
                "server": server,
                "docs": f"{server}/docs" if server else None,
                "mcp": f"{server}/mcp" if server else None,
                "llms": f"{server}/llms.txt" if server else None,
                "path": p["path"],
                "method": p["method"],
                "summary": p["summary"],
                "price": p["price"],
                "protocols": p.get("protocols") or [],
            })
    return rows


def html_page(title: str, description: str, canonical: str, body: str, jsonld: list, kind: str) -> str:
    ld_parts = []
    for obj in jsonld:
        payload = json.dumps(obj, ensure_ascii=False, indent=2)
        ld_parts.append(f'  <script type="application/ld+json">{payload}</script>')
    ld = "\n".join(ld_parts)
    return (
        "<!DOCTYPE html>\n"
        '<html lang="en">\n'
        "<head>\n"
        '  <meta charset="utf-8">\n'
        '  <meta name="viewport" content="width=device-width, initial-scale=1">\n'
        f"  <title>{esc(title)}</title>\n"
        f'  <meta name="description" content="{esc(description)}">\n'
        f'  <link rel="canonical" href="{esc(canonical)}">\n'
        '  <meta name="robots" content="index, follow, max-snippet:-1, max-image-preview:large">\n'
        f'  <link rel="stylesheet" href="{css_href(kind)}">\n'
        f"{ld}\n"
        "</head>\n"
        "<body>\n"
        '  <a class="skip" href="#main">Skip to content</a>\n'
        f"  {nav(kind)}\n"
        '  <main id="main">\n'
        f"{body}\n"
        "  </main>\n"
        f"  {footer(kind)}\n"
        "</body>\n"
        "</html>\n"
    )
def build_actor_record(actor: dict, searches: dict, fmf: dict) -> dict:
    slug = actor["name"]
    events = pricing_events(actor.get("currentPricingInfo") or {})
    comps, missing = resolve_competitors(slug, searches)
    if missing:
        raise SystemExit(f"{slug}: curated competitors missing from live search: {missing}")
    pf, ptitle = primary_free_price(events)
    mpp_cfg = MPP_MAP.get(slug)
    mpp_rows = endpoint_rows(fmf, mpp_cfg["endpoints"]) if mpp_cfg else []
    if mpp_cfg:
        wanted = sum(len(v) for v in mpp_cfg["endpoints"].values())
        if len(mpp_rows) != wanted:
            raise SystemExit(f"{slug}: expected {wanted} FMF endpoints, got {len(mpp_rows)}")
    return {
        "id": actor["id"],
        "name": slug,
        "title": actor["title"],
        "url": actor["url"],
        "description": actor_description(actor),
        "store_description": actor.get("description") or "",
        "pricing_model": (actor.get("currentPricingInfo") or {}).get("pricingModel"),
        "pricing_model_label": pricing_model_label((actor.get("currentPricingInfo") or {}).get("pricingModel")),
        "events": events,
        "primary_free_price": pf,
        "primary_event_title": ptitle,
        "users30": (actor.get("stats") or {}).get("totalUsers30Days"),
        "users": (actor.get("stats") or {}).get("totalUsers"),
        "runs": (actor.get("stats") or {}).get("totalRuns"),
        "is_verified": bool(actor.get("isVerified")),
        "categories": actor.get("categories") or [],
        "competitors": comps,
        "search_queries": SEARCH_QUERIES[slug],
        "siblings": SIBLINGS.get(slug, []),
        "mpp": mpp_cfg,
        "mpp_rows": mpp_rows,
    }


def comparison_table(rec: dict) -> str:
    rows = []
    self_price = []
    for ev in rec["events"]:
        mark = " (primary)" if ev["primary"] else ""
        self_price.append(f"{esc(ev['title'])}{mark}: {esc(format_event_price(ev))}")
    rows.append(
        '<tr class="self">\n'
        f'  <td><a href="{esc(rec["url"])}">{esc(rec["title"])}</a><br>'
        f'<code>publicrecords/{esc(rec["name"])}</code></td>\n'
        f'  <td>{esc(rec["pricing_model_label"])}<br>{"<br>".join(self_price)}</td>\n'
        f'  <td>{esc(rec["users30"])}</td>\n'
        f'  <td>Yes - pin <code>publicrecords/{esc(rec["name"])}</code> in '
        f'<code>npx @apify/actors-mcp-server</code></td>\n'
        "</tr>"
    )
    for c in rec["competitors"]:
        u30 = (c.get("stats") or {}).get("totalUsers30Days")
        model = pricing_model_label(c.get("pricingModel"))
        rows.append(
            "<tr>\n"
            f'  <td><a href="{esc(c["url"])}">{esc(c["title"])}</a><br>'
            f'<code>{esc(c["username"])}/{esc(c["name"])}</code></td>\n'
            f"  <td>{esc(model)}</td>\n"
            f"  <td>{esc(u30)}</td>\n"
            "  <td>See the Store page</td>\n"
            "</tr>"
        )
    note = ""
    if not rec["competitors"]:
        qs = ", ".join(f"\u201c{q}\u201d" for q in rec["search_queries"])
        note = (
            f'<p class="note">No like-for-like Apify Store comparable was present in the live '
            f"Store search results for {esc(qs)} on {esc(SEARCH_FETCHED_LABEL)}. Nearby results "
            f"were not the same product, so they are not listed as competitors.</p>"
        )
    queries = ", ".join(esc(q) for q in rec["search_queries"])
    return (
        '<div class="table-wrap">\n<table>\n'
        f"  <caption>Live Apify Store comparison for {esc(rec['title'])}. Competitor rows come from "
        f"Store search ({queries}). User counts are total users in the last 30 days, as returned by "
        "the Store API. Prices for Public Records Actors are the live event prices; competitor "
        "event prices were not copied unless present as a pricing model on the same Store payload.</caption>\n"
        "  <thead>\n    <tr>\n      <th>Actor</th>\n      <th>Pricing (live Store API)</th>\n"
        "      <th>Users, last 30 days</th>\n      <th>Apify MCP</th>\n    </tr>\n  </thead>\n"
        f"  <tbody>\n    {''.join(rows)}\n  </tbody>\n</table>\n</div>\n{note}"
    )


def mpp_block(rec: dict) -> str:
    if not rec["mpp"]:
        return ""
    cfg = rec["mpp"]
    rows = []
    for r in rec["mpp_rows"]:
        proto = ", ".join(r["protocols"])
        rows.append(
            f'<tr><td><a href="{esc(r["server"])}">{esc(r["key"])}</a><br>'
            f"{esc(r['title'])}</td>"
            f"<td><code>{esc(r['method'])} {esc(r['path'])}</code><br>{esc(r['summary'])}</td>"
            f"<td>{esc('$' + str(r['price']))} per call ({esc(proto)})</td>"
            f'<td><a href="{esc(r["docs"])}">docs</a> · '
            f'<a href="{esc(r["mcp"])}">MCP</a> · '
            f'<a href="{esc(r["llms"])}">llms.txt</a></td></tr>'
        )
    services = []
    seen = set()
    for r in rec["mpp_rows"]:
        if r["key"] in seen:
            continue
        seen.add(r["key"])
        services.append(
            f'<li><a href="{esc(r["server"])}">{esc(r["title"])}</a> '
            f'(<code>{esc(r["server"])}</code>)</li>'
        )
    return (
        '<section class="avenue" id="other-avenues">\n'
        "  <h2>Two avenues: Apify Store / Apify MCP and FMF Tools MPP / x402</h2>\n"
        f"  <p>{esc(cfg['blurb'])}</p>\n"
        "  <h3>FMF Tools pay-per-call endpoints (from inventory.json)</h3>\n"
        f"  <ul>{''.join(services)}</ul>\n"
        '  <div class="table-wrap">\n  <table>\n'
        "    <thead><tr><th>Service</th><th>Endpoint</th><th>Listed price</th><th>Links</th></tr></thead>\n"
        f"    <tbody>{''.join(rows)}</tbody>\n"
        "  </table>\n  </div>\n</section>"
    )


def actor_body(rec: dict, by_name: dict) -> str:
    pills = [f'<span class="pill accent">{esc(rec["pricing_model_label"])}</span>']
    if rec["is_verified"]:
        pills.append('<span class="pill">Verified on the Apify Store</span>')
    if rec["mpp"]:
        pills.append('<span class="pill">Unified comparator (Apify + FMF MPP / x402)</span>')
    sibs = []
    for s in rec["siblings"]:
        if s in by_name:
            sibs.append(f'<li><a href="../{esc(s)}/">{esc(by_name[s]["title"])}</a></li>')
    event_rows = []
    for ev in rec["events"]:
        event_rows.append(
            f"<tr><td>{esc(ev['title'])}<br><code>{esc(ev['key'])}</code></td>"
            f"<td>{'Yes' if ev['primary'] else 'No'}</td>"
            f"<td>{esc(format_event_price(ev))}</td></tr>"
        )
    sib_html = "".join(sibs) if sibs else "<li>See the full catalogue on the home page.</li>"
    return (
        f'  <p class="meta"><a href="../../index.html">All Actors</a> ·\n'
        f'    <a href="{esc(rec["url"])}">Open on the Apify Store</a> ·\n'
        f'    Actor ID <code>{esc(rec["id"])}</code></p>\n'
        f"  <h1>{esc(rec['title'])}</h1>\n"
        f'  <div class="pill-row">{"".join(pills)}</div>\n'
        f'  <p class="lede">{esc(rec["description"])}</p>\n'
        '  <div class="stats">\n'
        f'    <div class="stat"><b>{esc(rec["users30"])}</b> users, last 30 days</div>\n'
        f'    <div class="stat"><b>{esc(rec["users"])}</b> users, all time</div>\n'
        f'    <div class="stat"><b>{esc(rec["runs"])}</b> total runs</div>\n'
        "  </div>\n"
        f'  <p class="as-of">Figures as returned by the Apify Store API on {esc(STORE_FETCHED_LABEL)}.</p>\n'
        "\n  <h2>Live pricing</h2>\n"
        f"  <p>Pricing model: {esc(rec['pricing_model_label'])} (<code>{esc(rec['pricing_model'])}</code>). "
        "Event prices below are the live Store values, including any configured Store discount tiers.</p>\n"
        '  <div class="table-wrap">\n  <table>\n'
        "    <thead><tr><th>Event</th><th>Primary?</th><th>USD price by Store plan</th></tr></thead>\n"
        f"    <tbody>{''.join(event_rows)}</tbody>\n"
        "  </table>\n  </div>\n"
        "\n  <h2>How it compares on the Apify Store</h2>\n"
        f"  {comparison_table(rec)}\n"
        f"\n  {mpp_block(rec)}\n"
        "\n  <h2>Call it from Apify MCP</h2>\n"
        "  <p>Pin this Actor in the official Apify Actors MCP server "
        "(<code>npx @apify/actors-mcp-server</code>). Replace <code>YOUR_APIFY_TOKEN</code> "
        "with an Apify API token.</p>\n"
        f"  <pre><code>{esc(mcp_snippet(rec['name']))}</code></pre>\n"
        "\n  <h2>Call it from the Apify API</h2>\n"
        "  <p>Use the public input schema shown on the "
        f'<a href="{esc(rec["url"])}">Store page</a>. The snippet starts a run and returns dataset items.</p>\n'
        f"  <pre><code>{esc(api_snippet(rec['name']))}</code></pre>\n"
        "\n  <h2>Related Public Records Actors</h2>\n"
        f'  <ul class="tight">{sib_html}</ul>\n'
        "\n  <h2>FAQ</h2>\n"
        "  <h3>What does this Actor do?</h3>\n"
        f"  <p>{esc(rec['description'])}</p>\n"
        "  <h3>How is it priced?</h3>\n"
        f"  <p>It is billed as {esc(rec['pricing_model_label'])} on the Apify Store. Live event prices "
        f"as of {esc(STORE_FETCHED_LABEL)} are listed in the pricing table above.</p>\n"
        "  <h3>How do I run it from an MCP client?</h3>\n"
        f"  <p>Add <code>npx -y @apify/actors-mcp-server --actors publicrecords/{esc(rec['name'])}</code> "
        "to your MCP config with an <code>APIFY_TOKEN</code>, then call the Actor from your client. "
        f'You can also run it from the <a href="{esc(rec["url"])}">Apify Store page</a>.</p>\n'
    )


def actor_jsonld(rec: dict) -> list:
    offers = []
    for ev in rec["events"]:
        price = None
        if ev["tiers"] and "FREE" in ev["tiers"]:
            price = ev["tiers"]["FREE"]
        elif ev["price"] is not None:
            price = ev["price"]
        if price is None:
            continue
        price_s = f"{float(price):.6f}".rstrip("0").rstrip(".")
        offers.append({
            "@type": "Offer",
            "name": ev["title"],
            "price": price_s,
            "priceCurrency": "USD",
            "description": (
                f"{'Primary event. ' if ev['primary'] else ''}"
                f"Apify Store event '{ev['key']}' price on the FREE plan as of {STORE_FETCHED_LABEL}."
            ),
            "url": rec["url"],
        })
    software = {
        "@context": "https://schema.org",
        "@type": "SoftwareApplication",
        "name": rec["title"],
        "applicationCategory": "DeveloperApplication",
        "operatingSystem": "Apify platform",
        "url": rec["url"],
        "description": rec["description"],
        "identifier": rec["id"],
        "author": {
            "@type": "Organization",
            "name": "Public Records",
            "url": "https://apify.com/publicrecords",
        },
        "offers": offers[0] if len(offers) == 1 else offers,
        "sameAs": [page_url(rec["name"]), rec["url"]],
    }
    faq = {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": [
            {
                "@type": "Question",
                "name": "What does this Actor do?",
                "acceptedAnswer": {"@type": "Answer", "text": rec["description"]},
            },
            {
                "@type": "Question",
                "name": "How is it priced?",
                "acceptedAnswer": {
                    "@type": "Answer",
                    "text": (
                        f"It is billed as {rec['pricing_model_label']} on the Apify Store. "
                        f"Live event prices as of {STORE_FETCHED_LABEL} are listed on {page_url(rec['name'])}."
                    ),
                },
            },
            {
                "@type": "Question",
                "name": "How do I run it from an MCP client?",
                "acceptedAnswer": {
                    "@type": "Answer",
                    "text": (
                        f"Add npx -y @apify/actors-mcp-server --actors publicrecords/{rec['name']} "
                        f"to your MCP config with an APIFY_TOKEN, or run it from {rec['url']}."
                    ),
                },
            },
        ],
    }
    return [software, faq]


def index_body(records: list) -> str:
    groups_html = []
    for group, slugs in GROUPS.items():
        cards = []
        for slug in slugs:
            rec = next(r for r in records if r["name"] == slug)
            extra = " Unified Apify + FMF MPP / x402 comparator." if rec["mpp"] else ""
            cards.append(
                f'<article class="card"><h3><a href="actors/{esc(slug)}/">{esc(rec["title"])}</a></h3>'
                f'<p>{esc(one_line(rec["description"], 160))}</p>'
                f'<p>{esc(rec["pricing_model_label"])} · {esc(rec["users30"])} users in the last 30 days.{extra}</p>'
                "</article>"
            )
        groups_html.append(
            f'<section class="group"><h2>{esc(group)}</h2><div class="grid">{"".join(cards)}</div></section>'
        )
    return (
        "  <h1>Public Records Apify Actors - factual comparisons</h1>\n"
        '  <p class="lede">Side-by-side comparisons for all 28 Public Records Actors on the Apify Store, '
        "with live prices and 30-day user counts, verified competitor Store listings, copy-pasteable "
        "Apify MCP and API snippets, and - where a capability also exists as an FMF Tools MPP / x402 "
        "pay-per-call service - a single unified comparator that presents both avenues.</p>\n"
        f'  <p class="as-of">Store data as of {esc(STORE_FETCHED_LABEL)}. FMF Tools endpoint prices as of '
        f"{esc(INVENTORY_FETCHED_LABEL)}. Every price, user count, URL and competitor row on this site "
        'comes from those sources. Machine-readable copies: '
        '<a href="data/comparisons.jsonl">comparisons.jsonl</a> (CC0) and '
        '<a href="data/comparisons.csv">comparisons.csv</a> (CC0). Also '
        '<a href="llms.txt">llms.txt</a> and <a href="llms-full.txt">llms-full.txt</a>.</p>\n'
        + "".join(groups_html)
    )
def write_llms(records: list):
    lines = [
        "# Public Records Apify Actors",
        "",
        f"> Factual comparison corpus for 28 Public Records Actors. Store data as of {STORE_FETCHED_LABEL}.",
        "> Datasets are CC0 1.0. Site templates are MIT. No invented prices or user counts.",
        "",
        f"- Home: {BASE}/",
        f"- Full text: {BASE}/llms-full.txt",
        f"- Dataset (JSONL, CC0): {BASE}/data/comparisons.jsonl",
        f"- Dataset (CSV, CC0): {BASE}/data/comparisons.csv",
        "- Apify Store: https://apify.com/publicrecords",
        "- Apify MCP: npx @apify/actors-mcp-server",
        "",
        "## Actors",
        "",
    ]
    for rec in records:
        flag = " Unified comparator (Apify Store / Apify MCP + FMF Tools MPP / x402)." if rec["mpp"] else ""
        lines.append(f"- [{rec['title']}]({page_url(rec['name'])}): {one_line(rec['description'], 180)}{flag}")
        lines.append(f"  - Store: {rec['url']}")
        if rec["mpp_rows"]:
            seen = []
            for r in rec["mpp_rows"]:
                if r["server"] not in seen:
                    seen.append(r["server"])
                    lines.append(f"  - FMF Tools: {r['server']} - {r['title']}")
    lines += [
        "",
        "## How to call an Actor via Apify MCP",
        "",
        "```json",
        mcp_snippet("url-to-markdown").rstrip(),
        "```",
        "",
        "Replace `publicrecords/url-to-markdown` with any Actor slug listed above.",
        "",
    ]
    (ROOT / "llms.txt").write_text("\n".join(lines), encoding="utf-8")

    full = [
        "# Public Records Apify Actors - full comparison tables",
        "",
        f"Source: {STORE_API} on {STORE_FETCHED_LABEL}.",
        f"Competitor search: {SEARCH_API} on {SEARCH_FETCHED_LABEL}.",
        f"FMF Tools MPP / x402: inventory.json, {INVENTORY_FETCHED_LABEL}.",
        "All figures below are copied from those sources. Datasets: CC0 1.0. Templates: MIT.",
        "",
    ]
    for rec in records:
        full.append(f"## {rec['title']}")
        full.append("")
        full.append(rec["description"])
        full.append("")
        full.append(f"- Store: {rec['url']}")
        full.append(f"- Actor ID: `{rec['id']}`")
        full.append(f"- Comparison page: {page_url(rec['name'])}")
        full.append(f"- Pricing model: {rec['pricing_model_label']} (`{rec['pricing_model']}`)")
        full.append(f"- Users, last 30 days: {rec['users30']}")
        full.append(f"- Users, all time: {rec['users']}")
        full.append(f"- Total runs: {rec['runs']}")
        full.append("")
        full.append("| Event | Primary | USD price by Store plan |")
        full.append("| --- | --- | --- |")
        for ev in rec["events"]:
            full.append(
                f"| {ev['title']} (`{ev['key']}`) | {'yes' if ev['primary'] else 'no'} | {format_event_price(ev)} |"
            )
        full.append("")
        full.append("### Store comparison")
        full.append("")
        full.append("| Actor | Pricing | Users, last 30 days | MCP |")
        full.append("| --- | --- | --- | --- |")
        evs = "; ".join(
            f"{e['title']}{' (primary)' if e['primary'] else ''}: {format_event_price(e)}"
            for e in rec["events"]
        )
        full.append(
            f"| [{rec['title']}]({rec['url']}) (`publicrecords/{rec['name']}`) | "
            f"{rec['pricing_model_label']}: {evs} | {rec['users30']} | "
            f"Yes - `npx @apify/actors-mcp-server --actors publicrecords/{rec['name']}` |"
        )
        if rec["competitors"]:
            for c in rec["competitors"]:
                u30 = (c.get("stats") or {}).get("totalUsers30Days")
                full.append(
                    f"| [{c['title']}]({c['url']}) (`{c['username']}/{c['name']}`) | "
                    f"{pricing_model_label(c.get('pricingModel'))} | {u30} | See Store page |"
                )
        else:
            qs = ", ".join(f"\u201c{q}\u201d" for q in rec["search_queries"])
            full.append("")
            full.append(
                f"No like-for-like Apify Store comparable was present in the live Store search results for {qs} on {SEARCH_FETCHED_LABEL}."
            )
        full.append("")
        if rec["mpp_rows"]:
            full.append("### Unified avenues (Apify + FMF Tools MPP / x402)")
            full.append("")
            full.append(rec["mpp"]["blurb"])
            full.append("")
            full.append("| Service | Endpoint | Listed price | Links |")
            full.append("| --- | --- | --- | --- |")
            for r in rec["mpp_rows"]:
                proto = ", ".join(r["protocols"])
                full.append(
                    f"| [{r['key']}]({r['server']}) | `{r['method']} {r['path']}` - {r['summary']} | "
                    f"${r['price']} per call ({proto}) | [docs]({r['docs']}), [MCP]({r['mcp']}), [llms.txt]({r['llms']}) |"
                )
            full.append("")
        full.append("### Apify MCP snippet")
        full.append("")
        full.append("```json")
        full.append(mcp_snippet(rec["name"]).rstrip())
        full.append("```")
        full.append("")
        full.append("### Apify API snippet")
        full.append("")
        full.append("```bash")
        full.append(api_snippet(rec["name"]).rstrip())
        full.append("```")
        full.append("")
        if rec["siblings"]:
            full.append("Related: " + ", ".join(f"[{s}]({page_url(s)})" for s in rec["siblings"]))
            full.append("")
    (ROOT / "llms-full.txt").write_text("\n".join(full), encoding="utf-8")


def write_datasets(records: list):
    jsonl_path = ROOT / "data" / "comparisons.jsonl"
    with jsonl_path.open("w", encoding="utf-8") as fh:
        for rec in records:
            obj = {
                "actor_id": rec["id"],
                "actor_name": rec["name"],
                "title": rec["title"],
                "store_url": rec["url"],
                "comparison_url": page_url(rec["name"]),
                "description": rec["description"],
                "pricing_model": rec["pricing_model"],
                "pricing_events": [
                    {
                        "key": e["key"],
                        "title": e["title"],
                        "primary": e["primary"],
                        "price_usd": e["price"],
                        "tiered_price_usd": e["tiers"],
                    }
                    for e in rec["events"]
                ],
                "users_30_days": rec["users30"],
                "users_total": rec["users"],
                "runs_total": rec["runs"],
                "is_verified": rec["is_verified"],
                "apify_mcp": {
                    "server": "npx @apify/actors-mcp-server",
                    "actors_flag": f"publicrecords/{rec['name']}",
                },
                "competitors": [
                    {
                        "username": c["username"],
                        "name": c["name"],
                        "title": c["title"],
                        "store_url": c["url"],
                        "pricing_model": c.get("pricingModel"),
                        "users_30_days": (c.get("stats") or {}).get("totalUsers30Days"),
                        "users_total": (c.get("stats") or {}).get("totalUsers"),
                    }
                    for c in rec["competitors"]
                ],
                "competitor_search_queries": rec["search_queries"],
                "fmf_mpp": [
                    {
                        "service_key": r["key"],
                        "title": r["title"],
                        "server": r["server"],
                        "method": r["method"],
                        "path": r["path"],
                        "summary": r["summary"],
                        "price_usd": r["price"],
                        "protocols": r["protocols"],
                        "docs": r["docs"],
                        "mcp": r["mcp"],
                    }
                    for r in rec["mpp_rows"]
                ],
                "siblings": rec["siblings"],
                "store_fetched_at": STORE_FETCHED,
                "store_api": STORE_API,
                "license": "CC0-1.0",
            }
            fh.write(json.dumps(obj, ensure_ascii=False) + "\n")

    csv_path = ROOT / "data" / "comparisons.csv"
    fields = [
        "actor_id", "actor_name", "title", "store_url", "comparison_url",
        "pricing_model", "primary_event", "primary_event_price_free_usd",
        "users_30_days", "users_total", "runs_total", "is_verified",
        "row_type", "other_username", "other_name", "other_title", "other_url",
        "other_pricing_model", "other_users_30_days", "other_method", "other_path",
        "other_price_usd", "other_protocols", "store_fetched_at",
    ]
    with csv_path.open("w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=fields)
        w.writeheader()
        for rec in records:
            pf, ptitle = rec["primary_free_price"], rec["primary_event_title"]
            base = {
                "actor_id": rec["id"],
                "actor_name": rec["name"],
                "title": rec["title"],
                "store_url": rec["url"],
                "comparison_url": page_url(rec["name"]),
                "pricing_model": rec["pricing_model"],
                "primary_event": ptitle or "",
                "primary_event_price_free_usd": "" if pf is None else pf,
                "users_30_days": rec["users30"],
                "users_total": rec["users"],
                "runs_total": rec["runs"],
                "is_verified": rec["is_verified"],
                "store_fetched_at": STORE_FETCHED,
            }
            w.writerow({**base, "row_type": "actor"})
            for c in rec["competitors"]:
                w.writerow({
                    **base,
                    "row_type": "store_competitor",
                    "other_username": c["username"],
                    "other_name": c["name"],
                    "other_title": c["title"],
                    "other_url": c["url"],
                    "other_pricing_model": c.get("pricingModel"),
                    "other_users_30_days": (c.get("stats") or {}).get("totalUsers30Days"),
                })
            for r in rec["mpp_rows"]:
                w.writerow({
                    **base,
                    "row_type": "fmf_mpp_endpoint",
                    "other_username": "fmf-tools",
                    "other_name": r["key"],
                    "other_title": r["title"],
                    "other_url": r["server"],
                    "other_pricing_model": "MPP/x402 pay-per-call",
                    "other_method": r["method"],
                    "other_path": r["path"],
                    "other_price_usd": r["price"],
                    "other_protocols": ",".join(r["protocols"]),
                })


def write_robots_and_sitemap(records: list):
    robots = (
        "User-agent: *\nAllow: /\n\n"
        "User-agent: CCBot\nAllow: /\n\n"
        "User-agent: GPTBot\nAllow: /\n\n"
        "User-agent: OAI-SearchBot\nAllow: /\n\n"
        "User-agent: ClaudeBot\nAllow: /\n\n"
        "User-agent: PerplexityBot\nAllow: /\n\n"
        "User-agent: Google-Extended\nAllow: /\n\n"
        f"Sitemap: {BASE}/sitemap.xml\n"
    )
    (ROOT / "robots.txt").write_text(robots, encoding="utf-8")

    lastmod = "2026-11-27"
    urls = [
        ("/", lastmod, "1.0"),
        ("/llms.txt", lastmod, "0.8"),
        ("/llms-full.txt", lastmod, "0.8"),
        ("/data/comparisons.jsonl", lastmod, "0.7"),
        ("/data/comparisons.csv", lastmod, "0.7"),
    ]
    for rec in records:
        urls.append((f"/actors/{rec['name']}/", lastmod, "0.9"))
    parts = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">',
    ]
    for path, lm, pri in urls:
        loc = BASE + path
        parts.append("  <url>")
        parts.append(f"    <loc>{esc(loc)}</loc>")
        parts.append(f"    <lastmod>{lm}</lastmod>")
        parts.append("    <changefreq>weekly</changefreq>")
        parts.append(f"    <priority>{pri}</priority>")
        parts.append("  </url>")
    parts.append("</urlset>")
    parts.append("")
    (ROOT / "sitemap.xml").write_text("\n".join(parts), encoding="utf-8")


def write_readme(records: list):
    actor_lines = "\n".join(f"- [{r['title']}]({r['url']})" for r in records)
    text = f"""# Public Records Actor comparisons

Factual, AI-reader-optimized comparison pages for 28 Public Records Actors on the [Apify Store](https://apify.com/publicrecords).

Live Store prices, user counts, titles and competitor listings were read from the Apify Store API on {STORE_FETCHED_LABEL}. FMF Tools MPP / x402 endpoint URLs and prices were read from inventory.json during this build. Nothing in the tables was invented.

## Licenses

- Site templates, CSS and `build.py` are [MIT](LICENSE).
- Comparison datasets (`data/comparisons.jsonl`, `data/comparisons.csv`, and the snapshots in `data/source/`) are [CC0 1.0](DATA-LICENSE).

## Files

- [`index.html`](index.html) - catalogue
- [`actors/<slug>/index.html`](actors/) - one page per Actor
- [`llms.txt`](llms.txt) and [`llms-full.txt`](llms-full.txt)
- [`robots.txt`](robots.txt) (allows CCBot, GPTBot, OAI-SearchBot, ClaudeBot, PerplexityBot, Google-Extended, and `*`)
- [`sitemap.xml`](sitemap.xml)
- [`data/comparisons.jsonl`](data/comparisons.jsonl) and [`data/comparisons.csv`](data/comparisons.csv)

## Rebuild

```bash
python3 build.py
```

The builder reads only the snapshots in `data/source/` (captured from the Store API and inventory.json). It does not push to GitHub.

## Intended publish target

GitHub Pages on a new public repository `GeminiGeorge22/publicrecords-comparisons`, served at `{BASE}/`. The existing `GeminiGeorge22/publicrecords-mcp` repository does not have GitHub Pages enabled and is an MCP server project, so it is not the recommended host for this site.

## Actors in this corpus

{actor_lines}
"""
    (ROOT / "README.md").write_text(text, encoding="utf-8")


def write_nojekyll():
    (ROOT / ".nojekyll").write_text("", encoding="utf-8")
def validate(records: list) -> list:
    errors = []
    pages = list((ROOT / "actors").glob("*/index.html"))
    slugs = {p.parent.name for p in pages}
    expected = {r["name"] for r in records}
    if slugs != expected:
        errors.append(
            f"Actor pages {len(slugs)} != {len(expected)}: missing={expected-slugs} extra={slugs-expected}"
        )
    if len(expected) != 28 or len(pages) != 28:
        errors.append(f"Expected 28 Actor pages, got pages={len(pages)} records={len(expected)}")
    try:
        ET.parse(ROOT / "sitemap.xml")
    except Exception as e:
        errors.append(f"sitemap.xml invalid: {e}")
    sm = (ROOT / "sitemap.xml").read_text(encoding="utf-8")
    if f"{BASE}/llms.txt" not in sm or f"{BASE}/data/comparisons.jsonl" not in sm:
        errors.append("sitemap.xml missing llms.txt or data files")
    loc_count = len(re.findall(r"<loc>", sm))
    if loc_count != 5 + 28:
        errors.append(f"sitemap url count unexpected: {loc_count}")
    robots = (ROOT / "robots.txt").read_text(encoding="utf-8")
    for bot in ["CCBot", "GPTBot", "OAI-SearchBot", "ClaudeBot", "PerplexityBot", "Google-Extended", "User-agent: *"]:
        if bot not in robots:
            errors.append(f"robots.txt missing {bot}")
    htmls = [ROOT / "index.html"] + pages
    for path in htmls:
        text = path.read_text(encoding="utf-8")
        blocks = re.findall(r'<script type="application/ld\+json">(.*?)</script>', text, re.S)
        if not blocks:
            errors.append(f"No JSON-LD in {path.relative_to(ROOT)}")
        for b in blocks:
            try:
                obj = json.loads(b)
            except Exception as e:
                errors.append(f"JSON-LD invalid in {path.relative_to(ROOT)}: {e}")
                continue
            typ = obj.get("@type")
            if typ not in {"SoftwareApplication", "FAQPage", "ItemList", "WebSite"}:
                errors.append(f"Unexpected JSON-LD type {typ} in {path.relative_to(ROOT)}")
    lines = (ROOT / "data" / "comparisons.jsonl").read_text(encoding="utf-8").splitlines()
    if len(lines) != 28:
        errors.append(f"JSONL rows {len(lines)} != 28")
    for i, line in enumerate(lines, 1):
        try:
            obj = json.loads(line)
        except Exception as e:
            errors.append(f"JSONL line {i}: {e}")
            continue
        if obj.get("actor_name") not in expected:
            errors.append(f"JSONL unexpected actor {obj.get('actor_name')}")
    with (ROOT / "data" / "comparisons.csv").open(encoding="utf-8") as fh:
        rows = list(csv.DictReader(fh))
    actors_in_csv = {r["actor_name"] for r in rows if r["row_type"] == "actor"}
    if actors_in_csv != expected:
        errors.append(f"CSV actor rows mismatch: {expected-actors_in_csv}")
    ev = next(r for r in records if r["name"] == "email-verifier")
    desc = ev["description"].lower()
    if "does not check the mailbox" not in desc:
        errors.append("email-verifier must state it does not check the mailbox")
    if "domain, mx, and disposable" not in desc:
        errors.append("email-verifier must be described as a domain, MX, and disposable check")
    return errors


def main():
    actors, by_name, searches, fmf = load_sources()
    ordered = []
    seen = set()
    for slugs in GROUPS.values():
        for s in slugs:
            ordered.append(by_name[s])
            seen.add(s)
    leftover = [a for a in actors if a["name"] not in seen]
    if leftover:
        raise SystemExit(f"Actors not in GROUPS: {[a['name'] for a in leftover]}")
    records = [build_actor_record(a, searches, fmf) for a in ordered]

    item_list = {
        "@context": "https://schema.org",
        "@type": "ItemList",
        "name": "Public Records Apify Actors",
        "description": "Factual comparisons for 28 Public Records Actors on the Apify Store.",
        "numberOfItems": 28,
        "itemListElement": [
            {
                "@type": "ListItem",
                "position": i,
                "url": page_url(r["name"]),
                "name": r["title"],
            }
            for i, r in enumerate(records, 1)
        ],
    }
    website = {
        "@context": "https://schema.org",
        "@type": "WebSite",
        "name": "Public Records Actor comparisons",
        "url": page_url(),
        "description": (
            "Factual, AI-readable comparisons of Public Records Apify Actors, with live Store "
            "prices and unified FMF Tools MPP / x402 avenues where they overlap."
        ),
    }
    (ROOT / "index.html").write_text(
        html_page(
            title="Public Records Apify Actors - factual comparisons",
            description=(
                "Live-priced comparisons of 28 Public Records Apify Actors, with Store competitors, "
                "Apify MCP snippets, and unified FMF Tools MPP / x402 avenues."
            ),
            canonical=page_url(),
            body=index_body(records),
            jsonld=[website, item_list],
            kind="index",
        ),
        encoding="utf-8",
    )

    for rec in records:
        dest = ROOT / "actors" / rec["name"] / "index.html"
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(
            html_page(
                title=f"{rec['title']} - comparison, pricing and Apify MCP",
                description=meta_description(rec),
                canonical=page_url(rec["name"]),
                body=actor_body(rec, by_name),
                jsonld=actor_jsonld(rec),
                kind="actor",
            ),
            encoding="utf-8",
        )

    write_llms(records)
    write_datasets(records)
    write_robots_and_sitemap(records)
    write_readme(records)
    write_nojekyll()

    errors = validate(records)
    print(f"Wrote {len(records)} Actor pages + index.")
    if errors:
        print("VALIDATION ERRORS:")
        for e in errors:
            print(" -", e)
        raise SystemExit(1)
    n_comp = sum(len(r["competitors"]) for r in records)
    n_mpp = sum(1 for r in records if r["mpp"])
    print("Validation OK: 28/28 pages, sitemap, JSON-LD, JSONL/CSV.")
    print(f"Competitors resolved: {n_comp}. Unified MPP pages: {n_mpp}.")


if __name__ == "__main__":
    main()
