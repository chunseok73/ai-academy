# 29권 · 7 실습 6 확인 스크립트: my_llm.py의 ask(...)를 검사합니다
# 사용법: py 06_make_it_check.py [my_llm.py가 있는 폴더]  (안 주면 이 파일 옆 폴더)
# 진짜 LLM 대신 이 PC 안에 잠깐 띄운 "연습 서버"에 보내 검사하므로 Ollama가 없어도 됩니다.
import importlib.util
import json
import sys
import threading
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path

here = Path(__file__).parent
folder = Path(sys.argv[1]) if len(sys.argv) > 1 else here
target = folder / "my_llm.py"
got_requests = []


class Fake(BaseHTTPRequestHandler):
    def do_POST(self):
        body = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
        got_requests.append((self.path, body))
        n = len(got_requests)
        out = {"id": "chatcmpl-test", "object": "chat.completion", "model": body.get("model"),
               "choices": [{"index": 0, "finish_reason": "length" if n == 2 else "stop",
                            "message": {"role": "assistant", "content": f"  연습 답 {n}  \n"}}],
               "usage": {"prompt_tokens": 10 + n, "completion_tokens": 20 + n, "total_tokens": 30 + 2 * n}}
        data = json.dumps(out, ensure_ascii=False).encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def log_message(self, *args):
        pass


server = HTTPServer(("127.0.0.1", 0), Fake)
threading.Thread(target=server.serve_forever, daemon=True).start()
url = f"http://127.0.0.1:{server.server_port}/v1/chat/completions"

mod = None
if target.exists():
    spec = importlib.util.spec_from_file_location("my_llm", target)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
has = mod is not None and hasattr(mod, "ask")
checks = [("my_llm.py에 ask 함수가 있음", has)]
r1 = r2 = None
if has:
    r1 = mod.ask("질문1", url=url)
    r2 = mod.ask("질문2", system="역할", temperature=0.5, max_tokens=50, url=url)
b1 = got_requests[0][1] if len(got_requests) > 0 else {}
b2 = got_requests[1][1] if len(got_requests) > 1 else {}
checks += [
    ("model, temperature 0, max_tokens 300이 기본값으로 감",
     b1.get("model") == "qwen2.5:7b-instruct-q4_K_M" and b1.get("temperature") == 0 and b1.get("max_tokens") == 300),
    ("system이 없으면 user 메시지 하나만", b1.get("messages") == [{"role": "user", "content": "질문1"}]),
    ("system이 있으면 system이 앞, user가 뒤",
     b2.get("messages") == [{"role": "system", "content": "역할"}, {"role": "user", "content": "질문2"}]),
    ("temperature와 max_tokens를 바꿀 수 있음", b2.get("temperature") == 0.5 and b2.get("max_tokens") == 50),
    ("답의 앞뒤 공백을 지운 answer", isinstance(r1, dict) and r1.get("answer") == "연습 답 1"),
    ("prompt_tokens, completion_tokens, finish_reason",
     isinstance(r2, dict) and (r2.get("prompt_tokens"), r2.get("completion_tokens"), r2.get("finish_reason")) == (12, 22, "length")),
]
server.shutdown()
for name, good in checks:
    print("O" if good else "X", name)
print("성공" if all(g for _, g in checks) else "아직: X 표시된 항목을 확인하세요")
