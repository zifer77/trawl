# DISCLAIMER: public or authorized data only. Respect robots.txt and ToS. You are responsible for legal compliance.
import time, random, requests
class AdaptiveLimiter:
    def __init__(s, base=1.0, min_delay=1.0, max_delay=60.0): s.d=base; s.min=min_delay; s.max=max_delay; s.ok=0; s.last=0
    def wait(s):
        gap=s.d*random.uniform(0.8,1.3)-(time.time()-s.last)
        if gap>0: time.sleep(gap)
        s.last=time.time()
    def feedback(s,status,retry_after=None):
        ra=float(retry_after) if retry_after and str(retry_after).isdigit() else 0
        if status in (429,403,503): s.d=min(s.max,max(s.d*2,ra)); s.ok=0
        elif status<400:
            s.ok+=1
            if s.ok>=10: s.d=max(s.min,s.d*0.9); s.ok=0
    def get(s,sess,url,**kw):
        s.wait(); r=sess.get(url,**kw); s.feedback(r.status_code,r.headers.get("Retry-After")); return r
if __name__=="__main__":
    L=AdaptiveLimiter(); ss=requests.Session()
    for i in range(3): print(L.get(ss,"https://httpbin.org/status/200").status_code, round(L.d,2))
