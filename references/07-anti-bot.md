# G. Anti-Bot Advanced (5 teknik)
> Disclaimer: for public or authorized data only; respect robots.txt and the site ToS; you are responsible for legal compliance.
Principle: these systems score a combination of TLS, HTTP/2, JS fingerprint, behavior, and IP reputation. There is no permanent trick; the realistic order is: check for an official API -> real browser + residential proxy + natural behavior -> managed service. If the ToS forbids scraping, stop.

| System | Detection signs | Legitimate approach |
|---|---|---|
| DataDome | `datadome` cookie, redirect to captcha-delivery.com | Real browser (non-headless Playwright stealth) + residential/mobile proxy; reuse cookie per IP; managed service for large volume |
| Akamai Bot Manager | `_abck`, `bm_sz` cookies, sensor script | A real browser produces a valid sensor; curl_cffi for light endpoints; do not reverse the sensor for production |
| PerimeterX/HUMAN | `_px*` cookies, "Press & Hold" | Real browser, human-like delays, residential proxy, solver only where permitted |
| Kasada | `x-kpsdk-*` headers, early 429 | A real browser executes the Kasada JS; managed service |
| FingerprintJS | fpjs script, visitorId | Avoid fake uniformity: keep each session coherent, use real browser profiles (ref 08) |

## Quick detection
```python
import requests
def detect(url):
    r = requests.get(url, headers={"User-Agent":"Mozilla/5.0"}, timeout=20)
    ck = " ".join(r.cookies.keys()).lower(); h = {k.lower():v for k,v in r.headers.items()}
    sig = {"cloudflare":"cf-ray" in h or "__cf_bm" in ck, "datadome":"datadome" in ck,
           "akamai":"_abck" in ck or "bm_sz" in ck, "perimeterx":"_px" in ck, "kasada":any(k.startswith("x-kpsdk") for k in h)}
    return r.status_code, [k for k,v in sig.items() if v]
print(detect("https://example.com"))
```
## Real browser with natural behavior
```python
import random
from playwright.sync_api import sync_playwright
from playwright_stealth import Stealth
with Stealth().use_sync(sync_playwright()) as p:
    b = p.chromium.launch(headless=False); pg = b.new_page(viewport={"width":1366,"height":768}); pg.goto("https://example.com")
    for _ in range(4): pg.mouse.wheel(0, random.randint(200,600)); pg.wait_for_timeout(random.randint(600,1800))
    b.close()
```
Cost: managed services (Zyte/ScrapingBee/Bright Data Web Unlocker) run about $1-5 per 1k requests; often cheaper than engineering time.
