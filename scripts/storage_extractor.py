# DISCLAIMER: public or authorized data only. Respect robots.txt and ToS. You are responsible for legal compliance.
import json, sys
from playwright.sync_api import sync_playwright
IDB="""async()=>{const dbs=await indexedDB.databases();const out={};for(const {name} of dbs){out[name]={};const db=await new Promise((res,rej)=>{const r=indexedDB.open(name);r.onsuccess=()=>res(r.result);r.onerror=rej;});
for(const s of db.objectStoreNames){out[name][s]=await new Promise(res=>{const r=db.transaction(s).objectStore(s).getAll();r.onsuccess=()=>res(r.result);r.onerror=()=>res(null);});}db.close();}return out;}"""
SW="""async()=>{const o={};for(const n of await caches.keys()){o[n]=(await (await caches.open(n)).keys()).map(r=>r.url);}return o;}"""
def extract(url, state=None):
    with sync_playwright() as p:
        b=p.chromium.launch(); ctx=b.new_context(storage_state=state) if state else b.new_context(); pg=ctx.new_page(); pg.goto(url); pg.wait_for_load_state("networkidle")
        out={"localStorage":pg.evaluate("Object.fromEntries(Object.entries(localStorage))"),"sessionStorage":pg.evaluate("Object.fromEntries(Object.entries(sessionStorage))"),
             "indexedDB":pg.evaluate(IDB),"cacheStorage":pg.evaluate(SW),"cookies":ctx.cookies()}
        b.close(); return out
if __name__=="__main__":
    d=extract(sys.argv[1] if len(sys.argv)>1 else "https://example.com", sys.argv[2] if len(sys.argv)>2 else None)
    json.dump(d,open("storage.json","w"),indent=1,default=str); print({k:len(v) for k,v in d.items()})
