# DISCLAIMER: public or authorized data only. Respect robots.txt and ToS. You are responsible for legal compliance.
import random, requests
UAS=["Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36",
     "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36"]
def build(proxy=None, cookies=None, extra_headers=None, impersonate=None):
    if impersonate:
        from curl_cffi import requests as cr; s=cr.Session(impersonate=impersonate)
    else:
        s=requests.Session(); s.headers["User-Agent"]=random.choice(UAS)
    s.headers.update({"Accept":"text/html,application/xhtml+xml,application/json;q=0.9,*/*;q=0.8","Accept-Language":"id-ID,id;q=0.9,en;q=0.8"})
    if extra_headers: s.headers.update(extra_headers)
    if proxy: s.proxies={"http":proxy,"https":proxy}
    for k,v in (cookies or {}).items(): s.cookies.set(k,v)
    return s
if __name__=="__main__": print(build().get("https://httpbin.org/headers").json())
