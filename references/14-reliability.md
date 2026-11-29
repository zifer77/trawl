# N. Rate Limit & Reliability (4 teknik)
> Disclaimer: for public or authorized data only; respect robots.txt and the site ToS; you are responsible for legal compliance.
## 1. Exponential backoff + jitter
```python
import random, time, requests
def get(url, tries=6):
    for i in range(tries):
        r=requests.get(url,timeout=20)
        if r.status_code not in (429,500,502,503,504): return r
        ra=r.headers.get("Retry-After"); time.sleep(float(ra) if ra and ra.isdigit() else min(60,2**i)+random.random())
    raise RuntimeError("failed")
```
## 2. Request queue (RQ / Celery)  `pip install rq redis`
```python
from redis import Redis; from rq import Queue
q=Queue(connection=Redis()); job=q.enqueue("tasks.scrape","https://example.com",retry=None)   # worker: rq worker
```
```python
# Celery
from celery import Celery
app=Celery("s",broker="redis://localhost"); 
@app.task(bind=True,max_retries=5,rate_limit="60/m")
def scrape(self,u):
    try: ...
    except Exception as e: raise self.retry(exc=e,countdown=2**self.request.retries)
```
## 3. Retry with IP/UA/session rotation -> scripts/session_builder.py + proxy_rotator.py
## 4. Adaptive throttling -> scripts/rate_limiter.py
Rule: consecutive 429/403 -> slow down 2x; consecutive successes -> speed up 10%.
