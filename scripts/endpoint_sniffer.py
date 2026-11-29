# DISCLAIMER: public or authorized data only. Respect robots.txt and ToS. You are responsible for legal compliance.
import sys, json
from playwright.sync_api import sync_playwright
def sniff(url, wait=5000):
    found=[]
    with sync_playwright() as p:
        b=p.chromium.launch(); pg=b.new_page()
        def on_resp(r):
            q=r.request
            if q.resource_type in ("xhr","fetch"): found.append({"method":q.method,"url":r.url,"status":r.status,"ctype":r.headers.get("content-type",""),"post":q.post_data})
        pg.on("response", on_resp); pg.goto(url); pg.wait_for_load_state("networkidle"); pg.wait_for_timeout(wait); b.close()
    return found
if __name__=="__main__":
    out=sniff(sys.argv[1] if len(sys.argv)>1 else "https://example.com")
    print(json.dumps(out,indent=1,ensure_ascii=False)[:5000]); json.dump(out,open("endpoints.json","w"),indent=1)
