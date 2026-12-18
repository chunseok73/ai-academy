# 16권 · 4 실습 6 JSON으로 주고받기 (수업의 check_email, chart_data)
import json
import requests
from mini_web import start

base = start()
r = requests.get(base + "/check_email/", params={"email": "hong@hanmail.net"}, timeout=5)
print("(1) Content-Type:", r.headers["Content-Type"])
print("    본문 글자:", r.text)
data = r.json()
print("    r.json():", data, type(data).__name__, "/ is_exists:", data["is_exists"])

r = requests.get(base + "/check_email/", params={"email": "kim@hanmail.net"}, timeout=5)
print("(2) kim@hanmail.net:", r.json())

r = requests.get(base + "/chart/chart_data/", timeout=5)
print("(3) chart_data 본문:", r.text)
d = r.json()
for label, n in zip(d["labels"], d["data"]):
    print("   ", label, n)

print("(4) json.dumps 기본:", json.dumps({"addr": "서울시"}))
print("    ensure_ascii=False:", json.dumps({"addr": "서울시"}, ensure_ascii=False))
print("(5) JSON의 true, null → Python:", json.loads('{"ok": true, "n": null}'))
