# DISCLAIMER: public or authorized data only. Respect robots.txt and ToS. You are responsible for legal compliance.
import random, requests
from concurrent.futures import ThreadPoolExecutor
class ProxyRotator:
    def __init__(s, proxies, test_url="https://httpbin.org/ip", max_fail=3):
        s.all=list(proxies); s.fail={p:0 for p in s.all}; s.test=test_url; s.max_fail=max_fail; s.sticky={}
    def check(s,p):
        try: return requests.get(s.test,proxies={"http":p,"https":p},timeout=10).ok
        except Exception: return False
    def health(s):
        with ThreadPoolExecutor(10) as ex: res=list(ex.map(s.check,s.all))
        s.fail={p:(0 if ok else s.max_fail) for p,ok in zip(s.all,res)}; return [p for p,ok in zip(s.all,res) if ok]
    def alive(s): return [p for p in s.all if s.fail[p]<s.max_fail]
    def get_proxy(s, session_id=None):
        if session_id and s.sticky.get(session_id) in s.alive(): return s.sticky[session_id]
        a=s.alive()
        if not a: raise RuntimeError("no live proxies")
        p=random.choice(a)
        if session_id: s.sticky[session_id]=p
        return p
    def request(s,url,session_id=None,tries=4,**kw):
        for _ in range(tries):
            p=s.get_proxy(session_id)
            try:
                r=requests.get(url,proxies={"http":p,"https":p},timeout=20,**kw)
                if r.status_code in (403,429): s.fail[p]+=1; s.sticky.pop(session_id,None); continue
                s.fail[p]=0; return r
            except Exception: s.fail[p]+=1; s.sticky.pop(session_id,None)
        raise RuntimeError("failed after rotation")
if __name__=="__main__":
    pr=ProxyRotator(["http://user:pass@127.0.0.1:8080"]); print("alive:",pr.health())
