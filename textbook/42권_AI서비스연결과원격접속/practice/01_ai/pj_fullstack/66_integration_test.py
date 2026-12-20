# 42권 · 9 실습 66 연동 시험: 켜져 있는 서버에 진짜 HTTP로 차례로 부르기 (수업 10/13 _연동시험.py와 같은 생각)
# 사용: 서버를 켠 뒤  python 66_integration_test.py [주소]   (기본 http://127.0.0.1:8000)
import sys

import requests

BASE = sys.argv[1] if len(sys.argv) > 1 else "http://127.0.0.1:8000"
ok = ng = 0


def check(label, cond, got=""):
    global ok, ng
    ok, ng = (ok + 1, ng) if cond else (ok, ng + 1)
    print("O" if cond else "X", label, "" if cond else f"(받은 값: {got})")


try:
    h = requests.get(BASE + "/health", timeout=10)
except requests.ConnectionError:
    sys.exit(f"서버가 꺼져 있습니다: {BASE}")
check("health 200", h.status_code == 200, h.status_code)
check("health db ok", h.json().get("db") == "ok", h.json())
check("health ai ready", h.json()["ai"].get("ready") is True, h.json()["ai"])
rows = requests.get(BASE + "/reboards").json()
check("목록이 배열", isinstance(rows, list) and len(rows) > 0, type(rows))
idx = rows[-1]["idx"]
s1 = requests.post(f"{BASE}/ai/summary/{idx}", timeout=180)
check(f"요약 {idx}번 200", s1.status_code == 200, s1.text[:80])
check("요약 글자가 있음", bool(s1.json().get("summary")), s1.json())
s2 = requests.post(f"{BASE}/ai/summary/{idx}", timeout=180)
check("두 번째는 저장된 요약", s2.json().get("cached") is True, s2.json())
s3 = requests.post(f"{BASE}/ai/summary/999999")
check("없는 글 404", s3.status_code == 404, s3.status_code)
pre = requests.options(f"{BASE}/ai/summary/{idx}", headers={"Origin": "http://localhost:5173",
                                                             "Access-Control-Request-Method": "POST"})
check("화면 출처 허락(CORS)", pre.headers.get("access-control-allow-origin") == "http://localhost:5173", dict(pre.headers))
print(f"성공: {ok}개 모두 통과" if ng == 0 else f"{ng}개 실패 (통과 {ok}개)")
