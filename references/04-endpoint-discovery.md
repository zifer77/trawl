# D. Endpoint Discovery (8 teknik)
> Disclaimer: for public or authorized data only; respect robots.txt and the site ToS; you are responsible for legal compliance.

## 1. DevTools Network (manual)
F12 > Network > filter Fetch/XHR > reload > click a request > Copy as cURL (then convert to Python). Sign: the page renders via JS.
## 2. Playwright request interception
```python
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page()
    pg.on("request", lambda r: r.resource_type in ("xhr","fetch") and print(r.method, r.url))
    pg.on("response", lambda r: "json" in r.headers.get("content-type","") and print(r.status, r.url))
    pg.goto("https://example.com"); pg.wait_for_load_state("networkidle"); b.close()
```
## 3. Selenium performance log
```python
import json
from selenium import webdriver
o = webdriver.ChromeOptions(); o.set_capability("goog:loggingPrefs", {"performance":"ALL"})
d = webdriver.Chrome(options=o); d.get("https://example.com")
for e in d.get_log("performance"):
    m = json.loads(e["message"])["message"]
    if m["method"] == "Network.requestWillBeSent": print(m["params"]["request"]["url"])
d.quit()
```
## 4. MITM proxy
`pip install mitmproxy` -> `mitmdump -s save.py -p 8080`; point your device/browser proxy to 8080 and install the mitm certificate (only on devices you own).
```python
# save.py
from mitmproxy import http
def response(flow: http.HTTPFlow):
    if "json" in flow.response.headers.get("content-type",""): print(flow.request.method, flow.request.pretty_url)
```
## 5. JS source parsing
Lihat scripts/js_endpoint_parser.py (regex fetch/axios/XMLHttpRequest/path "/api/...").
## 6. Source map reconstruction
```python
import json, pathlib, requests
m = requests.get("https://example.com/static/app.js.map").json()
for name, src in zip(m["sources"], m.get("sourcesContent", [])):
    if src and "node_modules" not in name:
        p = pathlib.Path("recovered")/name.replace("webpack://","").lstrip("./"); p.parent.mkdir(parents=True, exist_ok=True); p.write_text(src)
```
## 7. Mobile app API reverse
For your own apps or with written permission. Flow: `apktool d app.apk` / `jadx -d out app.apk` -> search for "https://" and "@GET/@POST" (Retrofit). Dynamic: Frida hook (if pinning exists in your test app).
```javascript
// frida -U -f com.example.app -l hook.js  (hook OkHttp to log URLs, on a test app)
Java.perform(()=>{ const B=Java.use("okhttp3.Request$Builder"); B.url.overload("java.lang.String").implementation=function(u){console.log(u);return this.url(u);} });
```
## 8. GraphQL introspection
```python
import requests
q = "query{__schema{types{name fields{name args{name type{name}}}}}}"
r = requests.post("https://example.com/graphql", json={"query":q}); print(r.json()["data"]["__schema"]["types"][:3])
```
Note: introspection is often disabled; reconstruct queries from the JS bundle / traffic (persisted query hashes).
