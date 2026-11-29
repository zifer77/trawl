"""Adaptor 3 — LangChain agent.
DISCLAIMER: public or authorized data only; respect robots.txt, ToS, GDPR/CCPA/local law.
pip install langchain langchain-anthropic requests beautifulsoup4 lxml curl_cffi
"""
import sys, pathlib, json
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / "scripts"))
from langchain_core.tools import tool
from langchain_anthropic import ChatAnthropic
from langchain.agents import create_tool_calling_agent, AgentExecutor
from langchain_core.prompts import ChatPromptTemplate

SYSTEM = open(pathlib.Path(__file__).with_name("prompt_core.txt"), encoding="utf-8").read()

@tool
def check_robots(url: str) -> str:
    """Check robots.txt: whether the URL may be fetched."""
    from urllib import robotparser; from urllib.parse import urlparse
    p = urlparse(url); rp = robotparser.RobotFileParser(f"{p.scheme}://{p.netloc}/robots.txt"); rp.read()
    return json.dumps({"allowed": rp.can_fetch("*", url), "crawl_delay": rp.crawl_delay("*")})

@tool
def fetch_url(url: str, impersonate: str = "") -> str:
    """Fetch a URL (requests, or curl_cffi if impersonate is set, e.g. chrome124). Returns status + first 3000 chars."""
    import time
    if impersonate:
        from curl_cffi import requests as r; res = r.get(url, impersonate=impersonate, timeout=30)
    else:
        import requests; res = requests.get(url, headers={"User-Agent": "Mozilla/5.0"}, timeout=30)
    time.sleep(1); return f"{res.status_code}\n{res.text[:3000]}"

@tool
def detect_protection(url: str) -> str:
    """Detect anti-bot protection from headers/cookies."""
    import requests; r = requests.get(url, headers={"User-Agent": "Mozilla/5.0"}, timeout=20)
    ck = " ".join(r.cookies.keys()).lower(); h = {k.lower(): v for k, v in r.headers.items()}
    return json.dumps({"status": r.status_code, "cloudflare": "cf-ray" in h, "datadome": "datadome" in ck, "akamai": "_abck" in ck, "perimeterx": "_px" in ck})

@tool
def sniff_endpoints(url: str) -> str:
    """Capture XHR/fetch calls with Playwright."""
    from endpoint_sniffer import sniff; return json.dumps(sniff(url)[:30])[:4000]

@tool
def parse_js_endpoints(url: str) -> str:
    """Find endpoints in the page's JS bundles."""
    from js_endpoint_parser import run; return json.dumps(run(url))[:4000]

@tool
def cf_fetch(url: str) -> str:
    """Multi-technique Cloudflare (curl_cffi->cloudscraper->FlareSolverr->Playwright)."""
    from cf_bypass import fetch; r = fetch(url); return (r.text[:3000] if r else "failed")

TOOLS = [check_robots, fetch_url, detect_protection, sniff_endpoints, parse_js_endpoints, cf_fetch]
# Add more tools from scripts/ (cookie_manager, proxy_rotator, captcha_solver, storage_extractor, har_parser, rate_limiter, stealth_browser, fingerprint_tester) using the same pattern.

def build():
    llm = ChatAnthropic(model="claude-sonnet-4-6")
    prompt = ChatPromptTemplate.from_messages([("system", SYSTEM), ("human", "{input}"), ("placeholder", "{agent_scratchpad}")])
    return AgentExecutor(agent=create_tool_calling_agent(llm, TOOLS, prompt), tools=TOOLS, verbose=True)

# JSON-schema tools (for other frameworks)
TOOL_SCHEMAS = [{"name": t.name, "description": t.description, "input_schema": t.args_schema.model_json_schema()} for t in TOOLS]

if __name__ == "__main__":
    print(build().invoke({"input": "Check whether https://example.com may be scraped and detect its protection"})["output"])
