# Trawl

A complete web scraping toolkit for AI coding agents: 80 techniques across 15 categories, from plain HTTP to anti-bot handling, with runnable scripts and a built-in legal/ethics gate. One repo, works with every major agent and model.

> **Responsible use.** Trawl is for public data, data you are authorized to access, your own accounts, and testing your own systems. Respect robots.txt and each site's Terms of Service, avoid collecting personal data without a legal basis, and never overload a server. You are solely responsible for complying with applicable law (GDPR, CCPA, computer-misuse laws, and local equivalents).

## What it does

Give your agent a URL and a goal; it will:
1. Check robots.txt, ToS, and PII risk.
2. Detect the protection in front of the site.
3. Look for a hidden JSON/API endpoint before touching HTML.
4. Climb a cost ladder (requests -> API -> session -> TLS impersonation -> browser -> proxy -> captcha solver -> managed service), stopping at the cheapest level that works.
5. Print a pre-flight report, then scrape at a polite rate (default 1 req/s).

Example prompt:
```
Scrape https://example.com/products
Fields: name, price, rating, image URL
Output: products.json, max 200 items
```

## Coverage

| Area | Techniques |
|---|---|
| HTTP | requests, httpx (sync/async), curl_cffi, aiohttp, HTTP/2 |
| Cookies | jars, Set-Cookie parsing, persistence, browser injection, signed/JWT cookies, Playwright-to-requests sync |
| Session & auth | session reuse, JWT refresh, OAuth 2.0 (incl. PKCE), API keys, CSRF, Basic/Digest, refresh rotation |
| Endpoint discovery | DevTools, Playwright interception, Selenium logs, mitmproxy, JS bundle parsing, source maps, mobile API analysis, GraphQL introspection |
| Browsers | Playwright, Puppeteer, Selenium, undetected-chromedriver, stealth plugins |
| Cloudflare | curl_cffi, cloudscraper, FlareSolverr, stealth browser, cf_clearance reuse, Turnstile |
| Anti-bot | DataDome, Akamai, PerimeterX/HUMAN, Kasada, FingerprintJS (detection + legitimate approaches) |
| Fingerprints | JA3/JA4, headers, canvas, WebGL, AudioContext, navigator |
| Proxies | datacenter, residential, mobile, health checks, sticky sessions |
| Captcha | reCAPTCHA, hCaptcha, Turnstile, image OCR, audio |
| Storage | localStorage, IndexedDB, SQLite, Service Worker cache, HAR |
| Parsing | BeautifulSoup/lxml, regex, JSON, LLM extraction |
| Dynamic pages | infinite scroll, lazy loading, shadow DOM, iframes |
| Reliability | backoff + jitter, queues, rotation, adaptive throttling |
| Legal | robots.txt, ToS detection, rate limits, PII detection |

## Install

### Quick install (all supported tools)
```bash
git clone https://github.com/USERNAME/trawl.git
cd trawl
./install.sh
```
`install.sh` symlinks the repo into the skill folders of Claude Code, OpenCode, and the shared `~/.agents/skills` folder, installs the Python dependencies, and downloads Chromium for Playwright. Update later with `git pull`.

### Manual
```bash
pip install -r requirements.txt
playwright install chromium
```
Some optional packages (`ddddocr`, `undetected-chromedriver`) can fail on certain platforms; remove them from `requirements.txt` if needed. Playwright does not run on Termux; use the `requests`/`curl_cffi` scripts there.

### Verify
```bash
python scripts/fingerprint_tester.py
```

## Supported tools

| Tool / model | How it picks Trawl up |
|---|---|
| Claude Code | `SKILL.md` in `~/.claude/skills/trawl` (via `install.sh`) |
| OpenCode | `SKILL.md` in `~/.config/opencode/skill/trawl`, or `AGENTS.md` |
| Codex CLI, Aider, other `AGENTS.md` agents | `AGENTS.md` in the repo root |
| Gemini CLI | `GEMINI.md` |
| Cursor | `.cursorrules` |
| GitHub Copilot | `.github/copilot-instructions.md` |
| Custom GPT | `adapters/openai-custom-gpt.md` |
| LangChain | `adapters/langchain_agent.py` |
| CrewAI | `adapters/crewai_agent.py` |
| Any other model | paste `adapters/prompt_core.txt` as the system prompt |

Skill folder names and discovery paths differ between tool versions, so check your tool's docs if Trawl is not detected. Models without code execution can still use the references as guidance, but cannot run the scripts.

## Layout
```
SKILL.md          entry point (workflow, cost ladder, decision tree)
AGENTS.md         universal agent instructions (also CLAUDE.md, GEMINI.md, .cursorrules)
references/       15 technique guides (01-http-layer ... 15-legal-ethical)
scripts/          12 runnable helpers (cookies, sessions, sniffer, proxy, captcha, ...)
assets/           pre-flight report and scraper templates
adapters/         Custom GPT, LangChain, CrewAI, generic prompt
install.sh        one-command install
```

## Scripts

`cookie_manager`, `session_builder`, `endpoint_sniffer`, `js_endpoint_parser`, `cf_bypass`, `proxy_rotator`, `captcha_solver`, `fingerprint_tester`, `storage_extractor`, `har_parser`, `rate_limiter`, `stealth_browser`. Each one is a standalone Python file with a runnable `__main__`.

## License
MIT, see `LICENSE`.
