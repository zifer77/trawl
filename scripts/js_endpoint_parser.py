# DISCLAIMER: public or authorized data only. Respect robots.txt and ToS. You are responsible for legal compliance.
import re, sys, requests
from urllib.parse import urljoin
from bs4 import BeautifulSoup
Q = r"""[`"']"""
PAT=[r'fetch\(\s*'+Q+r'(.*?)'+Q, r'axios\.(?:get|post|put|delete|patch)\(\s*'+Q+r'(.*?)'+Q,
     r'\.open\(\s*'+Q+r'[A-Z]+'+Q+r'\s*,\s*'+Q+r'(.*?)'+Q, Q+r'(/(?:api|v\d|graphql|rest)/[\w\-/\.\{\}]*)'+Q,
     Q+r'(https?://[^`"\' ]+/(?:api|graphql)[^`"\' ]*)'+Q]
def parse(js): return sorted({m for p in PAT for m in re.findall(p,js) if len(m)>2})
def run(page_url):
    h=requests.get(page_url,timeout=20).text; srcs=[urljoin(page_url,s["src"]) for s in BeautifulSoup(h,"lxml").select("script[src]")]
    res={}
    for u in srcs:
        try: res[u]=parse(requests.get(u,timeout=20).text)
        except Exception as e: res[u]=[f"ERR {e}"]
    return res
if __name__=="__main__":
    for u,eps in run(sys.argv[1] if len(sys.argv)>1 else "https://example.com").items():
        print("##",u)
        for e in eps: print("  ",e)
