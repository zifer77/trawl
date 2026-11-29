# O. Legal & Ethical Layer (WAJIB)
> Disclaimer: for public or authorized data only; respect robots.txt and the site ToS; you are responsible for legal compliance.
## 1. robots.txt
```python
from urllib import robotparser
rp=robotparser.RobotFileParser("https://example.com/robots.txt"); rp.read()
print(rp.can_fetch("*","https://example.com/x"), rp.crawl_delay("*"))
```
## 2. ToS detection
```python
import re, requests
def tos_warn(base):
    for p in ("/terms","/tos","/terms-of-service","/syarat-ketentuan"):
        r=requests.get(base+p,timeout=15)
        if r.ok and re.search(r"scrap|crawl|robot|automated|bot|automat",r.text,re.I): return f"WARNING: {p} mentions rules or bans on automation"
```
## 3. Rate limit sopan
Default 1 req/detik, hormati Crawl-delay & Retry-After, scrape di luar jam sibuk.
## 4. PII
```python
import re
PII={"email":r"[\w.+-]+@[\w-]+\.[\w.]+","phone_id":r"(?:\+62|0)8\d{8,11}","nik":r"\b\d{16}\b","cc":r"\b(?:\d[ -]*?){13,16}\b"}
def has_pii(t): return {k:bool(re.search(v,t)) for k,v in PII.items()}
def mask(t):
    for v in PII.values(): t=re.sub(v,"[REDACTED]",t)
    return t
```
## Rules
Prefer official APIs/datasets; do not scrape behind a login without permission; do not bypass access controls; comply with GDPR/CCPA/local law; store the minimum data needed.
