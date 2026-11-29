# DISCLAIMER: public or authorized data only. Respect robots.txt and ToS. You are responsible for legal compliance.
import json
from playwright.sync_api import sync_playwright
CHECK="""()=>({webdriver:navigator.webdriver,ua:navigator.userAgent,platform:navigator.platform,languages:navigator.languages,plugins:navigator.plugins.length,
hw:navigator.hardwareConcurrency,mem:navigator.deviceMemory,tz:Intl.DateTimeFormat().resolvedOptions().timeZone,screen:[screen.width,screen.height],
chrome:!!window.chrome,webgl:(()=>{const c=document.createElement('canvas').getContext('webgl');if(!c)return null;const e=c.getExtension('WEBGL_debug_renderer_info');return e?[c.getParameter(e.UNMASKED_VENDOR_WEBGL),c.getParameter(e.UNMASKED_RENDERER_WEBGL)]:null})(),
headlessUA:/HeadlessChrome/.test(navigator.userAgent)})"""
def test(stealth=False, url="about:blank"):
    if stealth:
        from playwright_stealth import Stealth; mgr=Stealth().use_sync(sync_playwright())
    else: mgr=sync_playwright()
    with mgr as p:
        b=p.chromium.launch(); pg=b.new_page(); pg.goto(url); r=pg.evaluate(CHECK); b.close(); return r
def verdict(r):
    issues=[]
    if r["webdriver"]: issues.append("navigator.webdriver=true")
    if r["headlessUA"]: issues.append("UA mengandung HeadlessChrome")
    if r["plugins"]==0: issues.append("plugins kosong")
    if not r["languages"]: issues.append("languages kosong")
    if "SwiftShader" in json.dumps(r["webgl"]): issues.append("WebGL SwiftShader (indikasi headless)")
    return issues or ["no clear indicators"]
if __name__=="__main__":
    for st in (False,True):
        try: r=test(st); print("stealth" if st else "polos",json.dumps(r,ensure_ascii=False)); print("  ->",verdict(r))
        except Exception as e: print("error",e)
