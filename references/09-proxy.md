# I. Proxy & Network (5 teknik)
> Disclaimer: for public or authorized data only; respect robots.txt and the site ToS; you are responsible for legal compliance.
## 1. Datacenter rotation | 2. Residential (BrightData/Oxylabs/Smartproxy) | 3. Mobile 4G/5G
```python
import itertools, requests
POOL = itertools.cycle(["http://u:p@dc1:8000","http://u:p@dc2:8000"])
def get(url): px = next(POOL); return requests.get(url, proxies={"http":px,"https":px}, timeout=20)
# residential/mobile: format umum http://user-country-id-session-XYZ:pass@gate.provider.com:port
```
## 4. Health check + auto-rotate -> scripts/proxy_rotator.py
## 5. Sticky session
```python
import uuid
sid = uuid.uuid4().hex[:8]
proxy = f"http://user-session-{sid}:pass@gate.provider.com:7000"   # sintaks sesi berbeda tiap provider
```
| Type | Speed | Cost | Success | Note |
|---|---|---|---|---|
| Datacenter | high | ~$1/IP/mo | low-medium | sites without heavy protection |
| Residential | medium | ~$3-10/GB | high | Cloudflare/DataDome |
| Mobile | medium | ~$20-50/GB | very high | strict protection |
Ethics: use legitimate (consenting) proxy providers.
