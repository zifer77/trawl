---
name: trawl
description: Complete web scraping toolkit. Use when the user asks to scrape a site, extract data from a website, find hidden API endpoints, handle cookies/sessions/auth, or deal with 403/429/captcha/Cloudflare/anti-bot blocks on sites they are allowed to scrape. Covers HTTP clients, cookie and session handling, endpoint discovery, browser automation, fingerprinting, proxies, captcha, storage extraction, parsing, dynamic rendering, reliability, and legal checks.
---

# Trawl

## Workflow (always)
1. **Legal check first** (references/15-legal-ethical.md): robots.txt, ToS, PII.
2. **Climb the cost ladder** from level 1; move up only when the lower level fails.
3. **Print a pre-flight report** (assets/report_template.md) before running anything.
4. **Run politely**: default 1 request/second, honor Retry-After and Crawl-delay.

## Cost ladder (cheap to expensive)
| Lv | Technique | Use when |
|----|-----------|----------|
| 1 | requests/httpx + realistic headers | Static HTML, no protection |
| 2 | Internal API endpoint (XHR/JSON) | Data is loaded by JavaScript |
| 3 | Session + cookies + tokens (CSRF/JWT) | Login or state required |
| 4 | curl_cffi (TLS impersonation) | 403 despite correct headers |
| 5 | Playwright/Selenium (+stealth) | JS rendering is mandatory |
| 6 | Residential/mobile proxy + rotation | IP/ASN blocks |
| 7 | Captcha solver / FlareSolverr | Turnstile, reCAPTCHA, CF challenge |
| 8 | Managed service (Zyte, ScrapingBee, etc.) | Enterprise anti-bot; DIY not worth it |

## Decision tree
- Full HTML in response -> level 1, then parsing (ref 12)
- Page has data but response is empty -> find XHR endpoints (ref 04), level 2
- 401 / login redirect -> refs 02, 03
- 403 + `cf-ray` / `__cf_bm` -> ref 06 (curl_cffi -> cloudscraper -> FlareSolverr -> Playwright)
- Cookie `datadome` / `_abck` / `_px*` / header `x-kpsdk-*` -> ref 07
- 429 / `Retry-After` -> ref 14 (backoff + adaptive throttling)
- Captcha shown -> ref 10
- Data in localStorage / IndexedDB -> ref 11
- Infinite scroll / shadow DOM / iframe -> ref 13
- Headless detected (`navigator.webdriver`) -> refs 08, 05
- IP blocked -> ref 09

## Pre-flight report format
Protection detected | Technique chosen | Endpoints found | Cookies/session needed | Estimated cost | Rate limit | robots/ToS/PII status

## References (open only what you need)
01 http-layer, 02 cookies, 03 session-auth, 04 endpoint-discovery, 05 browser-automation, 06 cloudflare, 07 anti-bot, 08 fingerprint, 09 proxy, 10 captcha, 11 storage-state, 12 parsing, 13 dynamic-content, 14 reliability, 15 legal-ethical. Runnable helpers are in `scripts/`, templates in `assets/`.

## Ethics and disclaimer
Use only on public or authorized data, your own accounts, and systems you are allowed to test. Respect robots.txt and ToS, do not collect PII without a legal basis, do not overload servers. Do not use this for unauthorized access, account takeover, or anything unlawful. The user is solely responsible for compliance with local law (GDPR, CCPA, and equivalents).
