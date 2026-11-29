# DISCLAIMER: public or authorized data only. Respect robots.txt and ToS. You are responsible for legal compliance.
import json, sys, collections
def parse(path):
    har=json.load(open(path,encoding="utf-8"))["log"]["entries"]; eps=collections.OrderedDict(); cookies={}
    for e in har:
        rq,rs=e["request"],e["response"]; ct=next((h["value"] for h in rs["headers"] if h["name"].lower()=="content-type"),"")
        if "json" in ct or e.get("_resourceType") in ("xhr","fetch"):
            eps[(rq["method"],rq["url"].split("?")[0])]={"status":rs["status"],"ctype":ct,"post":(rq.get("postData") or {}).get("text"),"auth":[h["name"] for h in rq["headers"] if h["name"].lower() in ("authorization","x-csrf-token","x-api-key")]}
        for c in rq.get("cookies",[]): cookies[c["name"]]=c["value"]
        for c in rs.get("cookies",[]): cookies[c["name"]]=c["value"]
    return eps,cookies
if __name__=="__main__":
    eps,ck=parse(sys.argv[1])
    for (m,u),v in eps.items(): print(m,u,v["status"],v["auth"])
    print("cookies:",list(ck)); json.dump(ck,open("har_cookies.json","w"))
