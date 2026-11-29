"""Basic scraper template. Use only on sites that allow it."""
import time, httpx
from urllib import robotparser
from urllib.parse import urlparse
UA = "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/124 Safari/537.36"
def allowed(url, ua=UA):
    p = urlparse(url); rp = robotparser.RobotFileParser(f"{p.scheme}://{p.netloc}/robots.txt"); rp.read()
    return rp.can_fetch(ua, url)
def fetch(url):
    if not allowed(url): raise SystemExit("Disallowed by robots.txt")
    with httpx.Client(headers={"User-Agent": UA}, http2=True, timeout=20, follow_redirects=True) as c:
        r = c.get(url); time.sleep(1); r.raise_for_status(); return r
if __name__ == "__main__":
    print(fetch("https://example.com").text[:200])
