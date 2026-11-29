# A. HTTP & Request Layer (5 teknik)
> Disclaimer: for public or authorized data only; respect robots.txt and the site ToS; you are responsible for legal compliance.

| Technique | Speed | Cost | Success rate | Complexity |
|---|---|---|---|---|
| requests+session | medium | free | low-medium | low |
| httpx sync/async | fast | free | medium | low |
| curl_cffi | fast | free | high | low |
| aiohttp | very fast | free | medium | medium |
| HTTP/2 (h2/httpx) | fast | free | medium | medium |

## 1. requests + session
Sign: static HTML. Fits: no protection. `pip install requests`
```python
import requests
s = requests.Session()
s.headers.update({"User-Agent":"Mozilla/5.0 (X11; Linux x86_64) Chrome/124 Safari/537.36","Accept-Language":"id,en;q=0.8"})
r = s.get("https://example.com", timeout=20); print(r.status_code, len(r.text))
```
## 2. httpx (sync + async)  `pip install httpx[http2]`
```python
import httpx, asyncio
with httpx.Client(http2=True, timeout=20) as c: print(c.get("https://example.com").http_version)
async def main():
    async with httpx.AsyncClient(http2=True) as c:
        rs = await asyncio.gather(*[c.get(f"https://example.com/?p={i}") for i in range(3)])
        print([r.status_code for r in rs])
asyncio.run(main())
```
## 3. curl_cffi (TLS impersonation)  `pip install curl_cffi`
Sign: 403 although headers match a browser (JA3/JA4 fingerprint). Fits: light Cloudflare, light Akamai.
```python
from curl_cffi import requests as cr
r = cr.get("https://tls.browserleaks.com/json", impersonate="chrome124"); print(r.json().get("ja3_hash"))
```
## 4. aiohttp (concurrent)  `pip install aiohttp`
```python
import aiohttp, asyncio
async def fetch(s,u,sem):
    async with sem, s.get(u) as r: return r.status
async def main():
    sem = asyncio.Semaphore(3)
    async with aiohttp.ClientSession() as s:
        print(await asyncio.gather(*[fetch(s,"https://example.com",sem) for _ in range(5)]))
asyncio.run(main())
```
## 5. HTTP/2 client (h2, httpx)  `pip install h2 httpx[http2]`
```python
import httpx
with httpx.Client(http2=True) as c:
    r = c.get("https://www.google.com"); print(r.http_version)  # HTTP/2
```
Note: use HTTP/2 if the server rejects HTTP/1.1 or to mimic a browser.
