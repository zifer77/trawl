# K. Storage & State Extraction (5 teknik)
> Disclaimer: for public or authorized data only; respect robots.txt and the site ToS; you are responsible for legal compliance.
Only for your own browser/sessions or sites where you have permission.

## 1. localStorage / sessionStorage
```python
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(); pg.goto("https://example.com")
    print(pg.evaluate("Object.fromEntries(Object.entries(localStorage))"))
    print(pg.evaluate("Object.fromEntries(Object.entries(sessionStorage))")); b.close()
```
## 2. IndexedDB
```python
JS = """async()=>{const dbs=await indexedDB.databases(); const out={};
for(const {name} of dbs){ out[name]={}; const db=await new Promise((res,rej)=>{const r=indexedDB.open(name); r.onsuccess=()=>res(r.result); r.onerror=rej;});
 for(const s of db.objectStoreNames){ out[name][s]=await new Promise(res=>{const r=db.transaction(s).objectStore(s).getAll(); r.onsuccess=()=>res(r.result);});}
 db.close();} return out;}"""
# data = pg.evaluate(JS)
```
## 3. WebSQL / SQLite browser
WebSQL is deprecated; for your local Chrome profile, read the SQLite file directly (copy it first, with the browser closed):
```python
import sqlite3, shutil
shutil.copy("Default/Cookies","/tmp/c.db"); print(sqlite3.connect("/tmp/c.db").execute("select host_key,name from cookies limit 5").fetchall())
```
## 4. Service Worker cache
```python
JS = """async()=>{const o={}; for(const n of await caches.keys()){o[n]=(await (await caches.open(n)).keys()).map(r=>r.url);} return o;}"""
```
## 5. Browser cache & HAR
See scripts/har_parser.py. Export HAR: DevTools > Network > Save all as HAR.
Note: tokens/JWTs are often found in storage; store them safely and never commit them to a repo.
