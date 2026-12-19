# 34권 · 8 실습 12 확인 스크립트: my_ollama.py의 ask()와 OllamaError를 검사합니다
# 사용법: py 12_make_it_check.py [my_ollama.py가 있는 폴더]  (안 주면 이 파일 옆 폴더)
# 진짜 Ollama 대신 이 PC 안에 잠깐 띄운 가짜 서버로 검사합니다.
import http.server
import importlib.util
import json
import socket
import sys
import threading
from pathlib import Path

here = Path(__file__).parent
folder = Path(sys.argv[1]) if len(sys.argv) > 1 else here
target = folder / "my_ollama.py"
seen = []


class FakeOllama(http.server.BaseHTTPRequestHandler):
    def do_POST(self):
        body = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
        seen.append((self.path, body))
        if body.get("model") != "qwen2.5:7b-instruct-q4_K_M":
            code, out = 404, {"error": f"model '{body.get('model')}' not found"}
        else:
            code, out = 200, {"model": body["model"], "message": {"role": "assistant", "content": "  가짜 답입니다.\n"},
                              "done": True, "eval_count": 50, "eval_duration": 4_000_000_000}
        data = json.dumps(out, ensure_ascii=False).encode()
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def log_message(self, *a):          # 요청 기록은 출력하지 않음
        pass


server = http.server.HTTPServer(("127.0.0.1", 0), FakeOllama)
threading.Thread(target=server.serve_forever, daemon=True).start()
base = f"http://127.0.0.1:{server.server_port}"
with socket.socket() as s:              # 아무도 듣지 않는 포트 (연결 실패 검사용)
    s.bind(("127.0.0.1", 0))
    closed = f"http://127.0.0.1:{s.getsockname()[1]}"

mod = None
if target.exists():
    spec = importlib.util.spec_from_file_location("my_ollama", target)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
has = mod is not None and hasattr(mod, "ask") and hasattr(mod, "OllamaError")
checks = [("my_ollama.py에 ask 함수와 OllamaError가 있음", has)]


def error_of(**kw):
    try:
        mod.ask("안녕?", **kw)
    except mod.OllamaError as e:
        return str(e)
    except Exception as e:
        return f"다른 오류 {type(e).__name__}"
    return None


if has:
    r = mod.ask("안녕?", base=base)
    path, body = seen[0] if seen else ("", {})
    checks += [
        ("/api/chat 주소로 POST", path == "/api/chat"),
        ("stream은 False, 질문은 user 메시지", body.get("stream") is False
         and body.get("messages") == [{"role": "user", "content": "안녕?"}]),
        ("answer는 앞뒤 공백을 없앤 답", isinstance(r, dict) and r.get("answer") == "가짜 답입니다."),
        ("tokens 50, seconds 4.0 (나노초 -> 초)", isinstance(r, dict) and r.get("tokens") == 50 and r.get("seconds") == 4.0),
        ("tok_per_s 12.5", isinstance(r, dict) and r.get("tok_per_s") == 12.5),
    ]
    e404 = error_of(model="gemma3:4b", base=base)
    econ = error_of(base=closed, timeout=3)
    checks += [
        ("없는 모델 -> OllamaError에 'ollama pull gemma3:4b'", bool(e404) and "ollama pull gemma3:4b" in e404),
        ("연결 실패 -> OllamaError에 '연결'", bool(econ) and "연결" in econ),
    ]
server.shutdown()
for name, good in checks:
    print("O" if good else "X", name)
print("성공" if all(g for _, g in checks) and has else "아직: X 표시된 항목을 확인하세요")
