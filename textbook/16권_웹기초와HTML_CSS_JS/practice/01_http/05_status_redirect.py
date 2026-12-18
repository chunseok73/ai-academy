# 16권 · 4 실습 5 상태 코드와 리다이렉트
import requests
from mini_web import start

base = start()
print("(1) 주소별 상태 코드")
for path in ["/", "/nothing/", "/error/"]:
    r = requests.get(base + path, timeout=5)
    print(f"    {path} → {r.status_code} {r.reason}, ok={r.ok}")

r = requests.get(base + "/logout/", allow_redirects=False, timeout=5)
print("(2) /logout/ 응답 그대로:", r.status_code, r.reason, "/ Location:", r.headers["Location"])

r = requests.get(base + "/logout/", timeout=5)
print("(3) 따라가기:", [h.status_code for h in r.history], "→", r.status_code, r.url.replace(base, ""))

try:
    r = requests.get(base + "/error/", timeout=5)
    r.raise_for_status()
except requests.HTTPError as e:
    print("(4) raise_for_status:", str(e).replace(base, ""))
