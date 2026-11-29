# E. Browser Automation (5 teknik)
> Disclaimer: for public or authorized data only; respect robots.txt and the site ToS; you are responsible for legal compliance.

## 1. Playwright sync + async  `pip install playwright && playwright install chromium`
```python
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b = p.chromium.launch(headless=True); pg = b.new_page(); pg.goto("https://example.com"); print(pg.title()); b.close()
import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(); pg = await b.new_page(); await pg.goto("https://example.com"); print(await pg.title()); await b.close()
asyncio.run(main())
```
## 2. Puppeteer / pyppeteer  `npm i puppeteer`
```javascript
const puppeteer = require("puppeteer");
(async()=>{ const b=await puppeteer.launch(); const p=await b.newPage(); await p.goto("https://example.com"); console.log(await p.title()); await b.close(); })();
```
## 3. Selenium + WebDriver  `pip install selenium`
```python
from selenium import webdriver
d = webdriver.Chrome(); d.get("https://example.com"); print(d.title); d.quit()
```
## 4. undetected-chromedriver  `pip install undetected-chromedriver`
```python
import undetected_chromedriver as uc
d = uc.Chrome(); d.get("https://example.com"); print(d.title); d.quit()
```
## 5. Stealth plugins  `pip install playwright-stealth` / `npm i puppeteer-extra puppeteer-extra-plugin-stealth`
```python
from playwright.sync_api import sync_playwright
from playwright_stealth import Stealth
with Stealth().use_sync(sync_playwright()) as p:
    b = p.chromium.launch(); pg = b.new_page(); pg.goto("https://example.com"); b.close()
```
```javascript
const puppeteer = require("puppeteer-extra"); puppeteer.use(require("puppeteer-extra-plugin-stealth")());
```
| Technique | Speed | Cost | Success | Complexity |
|---|---|---|---|---|
| Playwright | medium | free | high | low |
| Puppeteer | medium | free | medium-high | low |
| Selenium | slow | free | low-medium | medium |
| undetected-cd | slow | free | high | medium |
| stealth | medium | free | medium-high | medium |
