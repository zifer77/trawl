# DISCLAIMER: public or authorized data only. Respect robots.txt and ToS. You are responsible for legal compliance.
# Only for sites that allow automation / testing your own systems.
import os, time, base64, requests
class CaptchaSolver:
    def __init__(s, provider="2captcha", key=None): s.p=provider; s.k=key or os.getenv("CAPTCHA_API_KEY")
    def _2c(s,data):
        data.update(key=s.k,json=1); i=requests.post("http://2captcha.com/in.php",data=data).json()
        if i["status"]!=1: raise RuntimeError(i)
        for _ in range(48):
            time.sleep(5); r=requests.get("http://2captcha.com/res.php",params={"key":s.k,"action":"get","id":i["request"],"json":1}).json()
            if r["status"]==1: return r["request"]
            if r["request"]!="CAPCHA_NOT_READY": raise RuntimeError(r)
        raise TimeoutError
    def _cs(s,task):
        t=requests.post("https://api.capsolver.com/createTask",json={"clientKey":s.k,"task":task}).json()
        if t.get("errorId"): raise RuntimeError(t)
        for _ in range(40):
            time.sleep(3); r=requests.post("https://api.capsolver.com/getTaskResult",json={"clientKey":s.k,"taskId":t["taskId"]}).json()
            if r.get("status")=="ready": return r["solution"]
        raise TimeoutError
    def recaptcha(s,sitekey,url,v3=False,action="verify"):
        if s.p=="2captcha":
            d={"method":"userrecaptcha","googlekey":sitekey,"pageurl":url}
            if v3: d.update(version="v3",action=action,min_score=0.7)
            return s._2c(d)
        return s._cs({"type":"ReCaptchaV3TaskProxyLess" if v3 else "ReCaptchaV2TaskProxyLess","websiteURL":url,"websiteKey":sitekey})["gRecaptchaResponse"]
    def hcaptcha(s,sitekey,url):
        if s.p=="2captcha": return s._2c({"method":"hcaptcha","sitekey":sitekey,"pageurl":url})
        return s._cs({"type":"HCaptchaTaskProxyLess","websiteURL":url,"websiteKey":sitekey})["gRecaptchaResponse"]
    def turnstile(s,sitekey,url):
        if s.p=="2captcha": return s._2c({"method":"turnstile","sitekey":sitekey,"pageurl":url})
        return s._cs({"type":"AntiTurnstileTaskProxyLess","websiteURL":url,"websiteKey":sitekey})["token"]
    def image(s,path):
        try:
            import ddddocr; return ddddocr.DdddOcr(show_ad=False).classification(open(path,"rb").read())
        except ImportError:
            return s._2c({"method":"base64","body":base64.b64encode(open(path,"rb").read()).decode()})
if __name__=="__main__": print("Set CAPTCHA_API_KEY then: CaptchaSolver().turnstile(sitekey,url)")
