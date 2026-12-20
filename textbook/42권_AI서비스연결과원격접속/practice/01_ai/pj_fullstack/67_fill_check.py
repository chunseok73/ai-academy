# 42권 · 9 실습 67 확인: python 67_fill_check.py [파일]   (AI는 mock 모드와 없는 주소로 시험)
import importlib.util
import os
import sys
from pathlib import Path

from fastapi import FastAPI
from fastapi.testclient import TestClient

path = Path(sys.argv[1] if len(sys.argv) > 1 else Path(__file__).parent / "67_fill_ai.py").resolve()
sys.path.insert(0, str(Path(__file__).parent))
ok = ng = 0


def check(label, got, want):
    global ok, ng
    same = got == want
    ok, ng = (ok + 1, ng) if same else (ok, ng + 1)
    print("O" if same else "X", label, "" if same else f"(나온 값 {got!r}, 맞는 값 {want!r})")


try:
    spec = importlib.util.spec_from_file_location("fill_ai", path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
except Exception as e:
    print("X 파일을 불러오지 못했습니다:", type(e).__name__, str(e).split("\n")[0][:60])
    print("빈칸을 모두 고친 뒤 다시 실행하세요")
    sys.exit()

app = FastAPI()
app.include_router(m.router)
c = TestClient(app, raise_server_exceptions=False)
os.environ.update({"AI_MODE": "mock"})
r = c.post("/ai/title/3")
check("있는 글은 200", r.status_code, 200)
check("제목 결과", r.json().get("title") if r.status_code == 200 else None, "[연습용 요약] 제목3 - 내용3")
check("없는 글은 404", c.post("/ai/title/999999").status_code, 404)
os.environ.update({"AI_MODE": "real", "OLLAMA_BASE": "http://127.0.0.1:9"})
r = c.post("/ai/title/3")
check("모델이 꺼지면 503", r.status_code, 503)
check("503의 이유", r.json().get("detail", "")[:10] if r.status_code == 503 else None, "MODEL_DOWN")
print(f"성공: {ok}개 모두 통과" if ng == 0 else f"{ng}개를 고치세요 (통과 {ok}개)")
