# J. Captcha (5 teknik)
> Disclaimer: for public or authorized data only; respect robots.txt and the site ToS; you are responsible for legal compliance.
Use solvers only on sites that allow automation or for testing your own systems. Prefer avoiding captchas (low rate, good IPs). Implementation: scripts/captcha_solver.py.

## 1. reCAPTCHA v2/v3 (2captcha)
```python
import requests, time
K="API_KEY"
def solve_recaptcha(sitekey, url, v3=False, action="verify"):
    d={"key":K,"method":"userrecaptcha","googlekey":sitekey,"pageurl":url,"json":1}
    if v3: d.update(version="v3",action=action,min_score=0.7)
    i=requests.post("http://2captcha.com/in.php",data=d).json()["request"]
    for _ in range(40):
        time.sleep(5); r=requests.get("http://2captcha.com/res.php",params={"key":K,"action":"get","id":i,"json":1}).json()
        if r["status"]==1: return r["request"]
```
The token is sent in the `g-recaptcha-response` field.
## 2. hCaptcha (CapSolver) | 3. Turnstile
```python
import requests, time
def capsolver(task):
    t=requests.post("https://api.capsolver.com/createTask",json={"clientKey":"KEY","task":task}).json()["taskId"]
    while True:
        time.sleep(3); r=requests.post("https://api.capsolver.com/getTaskResult",json={"clientKey":"KEY","taskId":t}).json()
        if r["status"]=="ready": return r["solution"]
hc = {"type":"HCaptchaTaskProxyLess","websiteURL":"https://x.com","websiteKey":"SITEKEY"}
ts = {"type":"AntiTurnstileTaskProxyLess","websiteURL":"https://x.com","websiteKey":"0x4AAA..."}
```
## 4. Image captcha (OCR)
```python
import ddddocr  # pip install ddddocr
print(ddddocr.DdddOcr(show_ad=False).classification(open("cap.png","rb").read()))
```
## 5. Audio captcha
```python
import speech_recognition as sr  # pip install SpeechRecognition pydub
r=sr.Recognizer()
with sr.AudioFile("audio.wav") as s: print(r.recognize_google(r.record(s)))
```
| Type | Speed | Cost | Success |
|---|---|---|---|
| reCAPTCHA v2 | 15-40 s | ~$1-3/1k | high |
| reCAPTCHA v3 | 5-15 s | ~$1-3/1k | medium |
| hCaptcha | 10-30 s | ~$1-3/1k | high |
| Turnstile | 3-10 s | ~$1-3/1k | high |
| Image OCR | <1 s | free | medium |
| Audio | 5 s | free | medium |
