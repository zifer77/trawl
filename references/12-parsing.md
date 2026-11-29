# L. Parsing & Extraction (4 teknik)
> Disclaimer: for public or authorized data only; respect robots.txt and the site ToS; you are responsible for legal compliance.
## 1. BeautifulSoup + lxml  `pip install beautifulsoup4 lxml`
```python
from bs4 import BeautifulSoup
s=BeautifulSoup(html,"lxml"); rows=[{"t":a.get_text(strip=True),"u":a["href"]} for a in s.select("h2 a[href]")]
from lxml import html as LH; LH.fromstring(html).xpath("//h2/a/@href")
```
## 2. Regex data terstruktur (JSON-LD, __NEXT_DATA__, harga)
```python
import re, json
nd=json.loads(re.search(r'<script id="__NEXT_DATA__"[^>]*>(.*?)</script>',html,re.S).group(1))
ld=[json.loads(x) for x in re.findall(r'<script type="application/ld\+json">(.*?)</script>',html,re.S)]
price=re.findall(r'(?:Rp|IDR)\s?([\d\.]+)',html)
```
## 3. JSON API
```python
data=r.json(); items=data.get("data",{}).get("items",[])
def walk(o,key):
    if isinstance(o,dict):
        for k,v in o.items():
            if k==key: yield v
            yield from walk(v,key)
    elif isinstance(o,list):
        for x in o: yield from walk(x,key)
```
## 4. LLM-based extraction (structured output)
```python
import anthropic, json
c=anthropic.Anthropic()
def extract(text,schema):
    m=c.messages.create(model="claude-sonnet-4-6",max_tokens=1000,system="Return ONLY valid JSON matching the schema.",messages=[{"role":"user","content":f"Schema:{schema}\nText:{text[:20000]}"}])
    return json.loads(m.content[0].text)
```
| Technique | Speed | Cost | Resilience to layout changes |
|---|---|---|---|
| BS4/lxml | high | free | low |
| Regex | high | free | low |
| JSON API | highest | free | high |
| LLM | low | token | high |
