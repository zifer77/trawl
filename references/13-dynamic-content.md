# M. Dynamic Content (4 teknik)
> Disclaimer: for public or authorized data only; respect robots.txt and the site ToS; you are responsible for legal compliance.
## 1. Infinite scroll
```python
def scroll_all(pg, pause=1200, max_rounds=50):
    last=0
    for _ in range(max_rounds):
        pg.mouse.wheel(0,4000); pg.wait_for_timeout(pause)
        h=pg.evaluate("document.body.scrollHeight")
        if h==last: break
        last=h
```
## 2. Lazy loading (IntersectionObserver)
```python
pg.evaluate("document.querySelectorAll('img[data-src]').forEach(i=>{i.src=i.dataset.src; i.scrollIntoView();})")
pg.wait_for_load_state("networkidle")
```
## 3. Shadow DOM
Playwright menembus open shadow root otomatis: `pg.locator("my-comp >> .item")`. Manual:
```python
pg.evaluate("document.querySelector('my-comp').shadowRoot.querySelector('.item').innerText")
```
## 4. iframe + cross-origin
```python
fr=pg.frame_locator("iframe#x"); print(fr.locator(".price").inner_text())
for f in pg.frames: print(f.url)       # cross-origin: access via the Playwright frame, not parent JS
```
