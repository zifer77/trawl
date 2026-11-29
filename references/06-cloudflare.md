# F. Cloudflare (6 teknik)
> Disclaimer: for public or authorized data only; respect robots.txt and the site ToS; you are responsible for legal compliance.
Signs: headers `cf-ray`, `server: cloudflare`, cookies `__cf_bm`/`cf_clearance`, "Just a moment..." page, 403/503.

## 1. curl_cffi impersonate
```python
from curl_cffi import requests as cr
r = cr.get("https://example.com", impersonate="chrome124"); print(r.status_code)
```
## 2. cloudscraper  `pip install cloudscraper` (only effective on older challenges)
```python
import cloudscraper
print(cloudscraper.create_scraper().get("https://example.com").status_code)
```
## 3. FlareSolverr (Docker)
`docker run -d -p 8191:8191 ghcr.io/flaresolverr/flaresolverr:latest`
```python
import requests
r = requests.post("http://localhost:8191/v1", json={"cmd":"request.get","url":"https://example.com","maxTimeout":60000}).json()
sol = r["solution"]; print(sol["status"], len(sol["response"])); cookies = sol["cookies"]; ua = sol["userAgent"]
```
## 4. Playwright + stealth + proxy residential
```python
from playwright.sync_api import sync_playwright
from playwright_stealth import Stealth
with Stealth().use_sync(sync_playwright()) as p:
    b = p.chromium.launch(headless=False, proxy={"server":"http://host:port","username":"u","password":"p"})
    pg = b.new_page(); pg.goto("https://example.com"); pg.wait_for_timeout(6000); print(pg.title()); b.close()
```
## 5. Reuse cf_clearance
cf_clearance is bound to IP + User-Agent (+ TLS). Use the same IP, UA, and impersonation profile.
```python
from curl_cffi import requests as cr
r = cr.get("https://example.com", impersonate="chrome124", headers={"User-Agent":UA}, cookies={"cf_clearance":TOKEN}, proxies={"https":SAME_PROXY})
```
## 6. Turnstile solving
See ref 10 and scripts/captcha_solver.py (sitekey from `data-sitekey`).

| Technique | Speed | Cost | Success | Complexity |
|---|---|---|---|---|
| curl_cffi | high | free | medium-high | low |
| cloudscraper | high | free | low | low |
| FlareSolverr | low | self-hosted | medium | medium |
| Playwright+stealth+proxy | low | proxy $$ | high | high |
| cf_clearance reuse | high | free | medium | medium |
| Turnstile solver | low | ~$1-3/1k | high | medium |
Note: if the site offers an official API/feed, use that instead.
