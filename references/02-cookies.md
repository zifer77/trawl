# B. Cookie Management (6 teknik)
> Disclaimer: for public or authorized data only; respect robots.txt and the site ToS; you are responsible for legal compliance.

## 1. Cookie jar
```python
import requests, httpx
s = requests.Session(); s.get("https://httpbin.org/cookies/set?a=1"); print(s.cookies.get_dict())
c = httpx.Client(); c.get("https://httpbin.org/cookies/set?b=2", follow_redirects=True); print(dict(c.cookies))
```
## 2. Parsing Set-Cookie (Domain, Path, Secure, HttpOnly, SameSite, Expires)
```python
from http.cookies import SimpleCookie
sc = SimpleCookie(); sc.load("sid=abc; Domain=.example.com; Path=/; Secure; HttpOnly; SameSite=Lax; Expires=Wed, 01 Jan 2031 00:00:00 GMT")
for k,m in sc.items(): print(k, m.value, dict(m))
```
## 3. Persistence (JSON / pickle)
```python
import json, pickle, requests
s = requests.Session()
json.dump(requests.utils.dict_from_cookiejar(s.cookies), open("c.json","w"))
s.cookies = requests.utils.cookiejar_from_dict(json.load(open("c.json")))
pickle.dump(s.cookies, open("c.pkl","wb")); s.cookies.update(pickle.load(open("c.pkl","rb")))
```
## 4. Injection from a browser (EditThisCookie JSON / Playwright storage_state)
```python
import json, requests
s = requests.Session()
for c in json.load(open("editthiscookie.json")):  # exported from your own browser
    s.cookies.set(c["name"], c["value"], domain=c.get("domain"), path=c.get("path","/"))
# Playwright: ctx = browser.new_context(storage_state="state.json")
```
## 5. Cookie signing (HMAC, JWT, terenkripsi)
Understand the format to validate your OWN sessions or debug; not for forging other people's sessions.
```python
import hmac, hashlib, base64, json
def sign(val, key): return val+"."+base64.urlsafe_b64encode(hmac.new(key,val.encode(),hashlib.sha256).digest()).decode()
def jwt_payload(tok):  # decode without verification, to inspect exp
    p = tok.split(".")[1]; p += "="*(-len(p)%4); return json.loads(base64.urlsafe_b64decode(p))
print(sign("user=1", b"secret"))
```
## 6. Sync Playwright -> requests
```python
from playwright.sync_api import sync_playwright
import requests
with sync_playwright() as p:
    b = p.chromium.launch(); ctx = b.new_context(); pg = ctx.new_page(); pg.goto("https://example.com")
    s = requests.Session()
    for c in ctx.cookies(): s.cookies.set(c["name"], c["value"], domain=c["domain"], path=c["path"])
    ua = pg.evaluate("navigator.userAgent"); s.headers["User-Agent"] = ua; b.close()
```
Note: UA and TLS must stay consistent with the browser the cookie came from (use curl_cffi if needed).
