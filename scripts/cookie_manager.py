# DISCLAIMER: public or authorized data only. Respect robots.txt and ToS. You are responsible for legal compliance.
import json, pickle, requests
def save_json(s, path): json.dump([{"name":c.name,"value":c.value,"domain":c.domain,"path":c.path,"secure":c.secure,"expires":c.expires} for c in s.cookies], open(path,"w"), indent=1)
def load_json(s, path):
    for c in json.load(open(path)): s.cookies.set(c["name"],c["value"],domain=c.get("domain"),path=c.get("path","/"))
def save_pickle(s, path): pickle.dump(s.cookies, open(path,"wb"))
def load_pickle(s, path): s.cookies.update(pickle.load(open(path,"rb")))
def inject_browser_export(s, path):
    """EditThisCookie / Cookie-Editor JSON."""
    for c in json.load(open(path)): s.cookies.set(c["name"],c["value"],domain=c.get("domain"),path=c.get("path","/"))
def from_playwright_state(s, path):
    for c in json.load(open(path))["cookies"]: s.cookies.set(c["name"],c["value"],domain=c["domain"],path=c["path"])
if __name__=="__main__":
    s=requests.Session(); s.get("https://httpbin.org/cookies/set?demo=1"); save_json(s,"cookies.json")
    s2=requests.Session(); load_json(s2,"cookies.json"); print(s2.cookies.get_dict())
