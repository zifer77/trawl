# DISCLAIMER: public or authorized data only. Respect robots.txt and ToS. You are responsible for legal compliance.
# Multi-technique: curl_cffi -> cloudscraper -> FlareSolverr -> Playwright. Only for sites that allow it.
import requests
def blocked(r): return r.status_code in (403,503) or "Just a moment" in r.text[:2000]
def t_curl_cffi(url,proxy=None):
    from curl_cffi import requests as cr; return cr.get(url,impersonate="chrome124",proxies={"https":proxy} if proxy else None,timeout=30)
def t_cloudscraper(url,proxy=None):
    import cloudscraper; return cloudscraper.create_scraper().get(url,timeout=30)
def t_flaresolverr(url,proxy=None,endpoint="http://localhost:8191/v1"):
    r=requests.post(endpoint,json={"cmd":"request.get","url":url,"maxTimeout":60000},timeout=90).json()["solution"]
    class R: status_code=r["status"]; text=r["response"]; cookies=r["cookies"]; ua=r["userAgent"]
    return R
def t_playwright(url,proxy=None):
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        b=p.chromium.launch(headless=False,proxy={"server":proxy} if proxy else None); pg=b.new_page(); pg.goto(url); pg.wait_for_timeout(8000)
        html=pg.content(); ck=pg.context.cookies(); b.close()
    class R: status_code=200; text=html; cookies=ck
    return R
def fetch(url,proxy=None):
    for fn in (t_curl_cffi,t_cloudscraper,t_flaresolverr,t_playwright):
        try:
            r=fn(url,proxy)
            if not blocked(r): print("OK via",fn.__name__); return r
            print(fn.__name__,"blocked")
        except Exception as e: print(fn.__name__,"error:",e)
if __name__=="__main__":
    import sys; r=fetch(sys.argv[1] if len(sys.argv)>1 else "https://example.com"); print(r and r.text[:200])
