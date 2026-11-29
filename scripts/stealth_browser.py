# DISCLAIMER: public or authorized data only. Respect robots.txt and ToS. You are responsible for legal compliance.
from playwright.sync_api import sync_playwright
INIT="""Object.defineProperty(navigator,'webdriver',{get:()=>undefined});Object.defineProperty(navigator,'languages',{get:()=>['id-ID','id','en-US']});window.chrome=window.chrome||{runtime:{}};"""
def launch(p, headless=False, proxy=None, state=None, locale="id-ID", tz="Asia/Jakarta"):
    b=p.chromium.launch(headless=headless,proxy=proxy,args=["--disable-blink-features=AutomationControlled"])
    ctx=b.new_context(viewport={"width":1366,"height":768},locale=locale,timezone_id=tz,storage_state=state)
    ctx.add_init_script(INIT)
    try:
        from playwright_stealth import Stealth; Stealth().apply_stealth_sync(ctx)
    except Exception: pass
    return b,ctx
if __name__=="__main__":
    with sync_playwright() as p:
        b,ctx=launch(p,headless=True); pg=ctx.new_page(); pg.goto("https://example.com"); print(pg.title(), pg.evaluate("navigator.webdriver")); b.close()
