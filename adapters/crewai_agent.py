"""Adaptor 4 — CrewAI.
DISCLAIMER: public or authorized data only; respect robots.txt, ToS, GDPR/CCPA/local law.
pip install crewai crewai-tools
"""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from crewai import Agent, Task, Crew
from crewai.tools import tool

@tool("check_robots")
def check_robots(url: str) -> str:
    """Check robots.txt for a URL."""
    from urllib import robotparser; from urllib.parse import urlparse
    p = urlparse(url); rp = robotparser.RobotFileParser(f"{p.scheme}://{p.netloc}/robots.txt"); rp.read()
    return f"allowed={rp.can_fetch('*', url)} delay={rp.crawl_delay('*')}"

@tool("fetch_url")
def fetch_url(url: str) -> str:
    """Fetch a URL with curl_cffi (TLS chrome124); falls back to requests."""
    import time
    try:
        from curl_cffi import requests as r; res = r.get(url, impersonate="chrome124", timeout=30)
    except Exception:
        import requests; res = requests.get(url, timeout=30)
    time.sleep(1); return f"{res.status_code}\n{res.text[:3000]}"

planner = Agent(
    role="Scraping Strategist & Compliance Officer",
    goal="Pick the cheapest scraping technique that works while staying compliant with robots.txt, ToS, and PII protection.",
    backstory="Data engineering veteran with 10 years of experience. Knows all 80 techniques (HTTP, cookies, session/auth, endpoint discovery, browser automation, Cloudflare/anti-bot, fingerprinting, proxies, captcha, storage, parsing, dynamic rendering, reliability, legal) and always climbs the cost ladder from level 1 to 8. Refuses work that breaks the law or a site's ToS.",
    tools=[check_robots], allow_delegation=True, verbose=True)
engineer = Agent(
    role="Senior Scraping Engineer",
    goal="Implement a reliable scraper (session, cookies, API endpoints, retry, throttling) and extract structured data.",
    backstory="Expert in requests/httpx/curl_cffi, Playwright, mitmproxy, JS bundle and HAR parsing. Uses the scripts/ folder of the trawl skill. Defaults to 1 request/second.",
    tools=[fetch_url], verbose=True)

def run(url: str, goal: str):
    t1 = Task(description=f"Untuk {url}: cek robots/ToS/PII, deteksi proteksi, tulis laporan pra-eksekusi (proteksi, teknik, endpoint, cookie/session, biaya, rate limit).", expected_output="Laporan pra-eksekusi lengkap", agent=planner)
    t2 = Task(description=f"Based on the report, extract: {goal}. Return JSON.", expected_output="JSON data + summary of the technique used", agent=engineer, context=[t1])
    return Crew(agents=[planner, engineer], tasks=[t1, t2], verbose=True).kickoff()

if __name__ == "__main__":
    print(run("https://example.com", "the page title"))
