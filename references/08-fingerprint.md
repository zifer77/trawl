# H. Fingerprint Spoofing (6 teknik)
> Disclaimer: for public or authorized data only; respect robots.txt and the site ToS; you are responsible for legal compliance.
Principle: **consistency** (UA, platform, language, timezone, GPU, resolution must agree) matters more than randomness.

## 1. TLS JA3/JA4 — curl_cffi
```python
from curl_cffi import requests as cr
for ver in ("chrome124","safari17_0","firefox133"): print(ver, cr.get("https://tls.browserleaks.com/json", impersonate=ver).json()["ja3_hash"])
```
## 2. UA rotation + header realistis
```python
import random
PROFILES = [
 {"User-Agent":"Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36","sec-ch-ua":'"Chromium";v="124", "Google Chrome";v="124", "Not-A.Brand";v="99"',"sec-ch-ua-platform":'"Windows"',"sec-ch-ua-mobile":"?0"},
 {"User-Agent":"Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36","sec-ch-ua":'"Chromium";v="124", "Google Chrome";v="124", "Not-A.Brand";v="99"',"sec-ch-ua-platform":'"macOS"',"sec-ch-ua-mobile":"?0"}]
def headers(): return {**random.choice(PROFILES),"Accept":"text/html,application/xhtml+xml,*/*;q=0.8","Accept-Language":"id-ID,id;q=0.9,en;q=0.8","Upgrade-Insecure-Requests":"1"}
```
## 3-6. Canvas, WebGL, AudioContext, Navigator (init script Playwright)
```python
INIT = """
Object.defineProperty(navigator,'webdriver',{get:()=>undefined});
Object.defineProperty(navigator,'languages',{get:()=>['id-ID','id','en-US']});
Object.defineProperty(navigator,'platform',{get:()=>'Win32'});
Object.defineProperty(navigator,'plugins',{get:()=>[1,2,3,4,5]});
const _g=HTMLCanvasElement.prototype.toDataURL; HTMLCanvasElement.prototype.toDataURL=function(...a){const c=this.getContext('2d'); if(c){const d=c.getImageData(0,0,1,1); d.data[0]^=1; c.putImageData(d,0,0);} return _g.apply(this,a);};
const _p=WebGLRenderingContext.prototype.getParameter; WebGLRenderingContext.prototype.getParameter=function(x){ if(x===37445) return 'Intel Inc.'; if(x===37446) return 'Intel Iris OpenGL Engine'; return _p.call(this,x); };
const _a=AudioBuffer.prototype.getChannelData; AudioBuffer.prototype.getChannelData=function(){const d=_a.apply(this,arguments); for(let i=0;i<d.length;i+=100) d[i]+=1e-7; return d;};
"""
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b = p.chromium.launch(); ctx = b.new_context(locale="id-ID", timezone_id="Asia/Jakarta"); ctx.add_init_script(INIT)
    pg = ctx.new_page(); pg.goto("https://example.com"); print(pg.evaluate("navigator.webdriver")); b.close()
```
Test with scripts/fingerprint_tester.py.
| Technique | Speed | Cost | Success | Complexity |
|---|---|---|---|---|
| JA3/JA4 | high | free | high | low |
| UA+header | high | free | medium | low |
| Canvas/WebGL/Audio | medium | free | medium | high |
| Navigator | medium | free | medium | low |
