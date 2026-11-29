# C. Session & Auth (7 teknik)
> Disclaimer: for public or authorized data only; respect robots.txt and the site ToS; you are responsible for legal compliance.

## 1. Session reuse (pooling + cookie + header)
```python
import requests
from requests.adapters import HTTPAdapter
s = requests.Session(); s.mount("https://", HTTPAdapter(pool_connections=10, pool_maxsize=10))
s.headers["Accept"] = "application/json"
```
## 2. JWT extraction & refresh
```python
import time, json, base64
def exp(tok):
    p = tok.split(".")[1]; p += "="*(-len(p)%4); return json.loads(base64.urlsafe_b64decode(p))["exp"]
def ensure(tok, refresh_fn):
    return tok if exp(tok) - time.time() > 60 else refresh_fn()
# token sources: JSON response, localStorage (page.evaluate), or cookie
```
## 3. OAuth 2.0 (code, client credentials, PKCE)
```python
import base64, hashlib, os, requests
def pkce():
    v = base64.urlsafe_b64encode(os.urandom(32)).rstrip(b"=").decode()
    c = base64.urlsafe_b64encode(hashlib.sha256(v.encode()).digest()).rstrip(b"=").decode(); return v, c
def client_credentials(url, cid, secret):
    return requests.post(url, data={"grant_type":"client_credentials"}, auth=(cid,secret)).json()["access_token"]
def exchange_code(url, cid, code, redirect, verifier):
    return requests.post(url, data={"grant_type":"authorization_code","client_id":cid,"code":code,"redirect_uri":redirect,"code_verifier":verifier}).json()
```
## 4. API key / Bearer extraction
```python
import re
def find_keys(js): return re.findall(r'(?:api[_-]?key|authorization|bearer)["\']?\s*[:=]\s*["\']([\w\-\.]{16,})', js, re.I)
# header: s.headers["Authorization"] = f"Bearer {token}"
```
## 5. CSRF (hidden input, meta, header)
```python
from bs4 import BeautifulSoup
def csrf(html):
    h = BeautifulSoup(html, "lxml")
    el = h.select_one('input[name*=csrf],input[name=_token],meta[name=csrf-token]')
    return el and (el.get("value") or el.get("content"))
# send: data={"_token":t} or headers={"X-CSRF-Token":t}; cookie XSRF-TOKEN -> header X-XSRF-TOKEN
```
## 6. Basic & Digest auth
```python
import requests
from requests.auth import HTTPBasicAuth, HTTPDigestAuth
requests.get("https://httpbin.org/basic-auth/u/p", auth=HTTPBasicAuth("u","p"))
requests.get("https://httpbin.org/digest-auth/auth/u/p", auth=HTTPDigestAuth("u","p"))
```
## 7. Refresh rotation & re-login otomatis
```python
import requests
class AuthSession(requests.Session):
    def __init__(s, login_fn, refresh_fn): super().__init__(); s.login_fn, s.refresh_fn = login_fn, refresh_fn; s.tok = login_fn()
    def request(s, *a, **k):
        k.setdefault("headers", {})["Authorization"] = f"Bearer {s.tok}"
        r = super().request(*a, **k)
        if r.status_code == 401:
            try: s.tok = s.refresh_fn()      # refresh tokens usually rotate: store the new one
            except Exception: s.tok = s.login_fn()
            k["headers"]["Authorization"] = f"Bearer {s.tok}"; r = super().request(*a, **k)
        return r
```
Note: only for your own accounts or accounts you are authorized to use.
