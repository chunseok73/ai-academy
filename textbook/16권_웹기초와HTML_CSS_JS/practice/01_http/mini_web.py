# 16권 · 연습 웹 서버: 요청을 받아 응답을 돌려주는 아주 작은 서버입니다.
# 4-3부터 배우는 Django의 urls.py(주소 → 함수)와 views.py(함수 → 응답)를 작게 흉내 냈습니다.
# 직접 띄워 보려면: py mini_web.py  → 브라우저에서 http://127.0.0.1:8000/
import json
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs, urlsplit

MEMBERS = ["hong@hanmail.net", "lee@hanmail.net"]        # 가입한 회원 (수업 08/28과 같은 두 명)
ADDRESSES = [("홍길동", "서울시"), ("김유신", "서울시"), ("강감찬", "서울시"), ("이순신", "부산시"),
             ("장영실", "부산시"), ("유관순", "광주시"), ("세종대왕", "대전시"), ("신사임당", "인천시"),
             ("안중근", "서울시"), ("박찬호", "광주시")]   # 수업 09/02 차트용 주소록 10명
LAST = {}                                                 # 마지막으로 받은 요청 (실습에서 들여다보기용)


class Handler(BaseHTTPRequestHandler):
    def send(self, status, body, ctype="text/html; charset=utf-8", headers=()):
        data = body.encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(data)))
        for k, v in headers:
            self.send_header(k, v)
        self.end_headers()
        self.wfile.write(data)

    def handle_any(self):
        parts = urlsplit(self.path)
        length = int(self.headers.get("Content-Length", 0))
        body = self.rfile.read(length).decode("utf-8") if length else ""
        LAST.update(requestline=self.requestline, headers=dict(self.headers), body=body)
        GET = {k: v[0] for k, v in parse_qs(parts.query).items()}     # Django의 request.GET
        POST = {k: v[0] for k, v in parse_qs(body).items()}           # Django의 request.POST

        if parts.path == "/":
            self.send(200, "<h1>연습 서버 홈</h1>")
        elif parts.path == "/echo/":
            self.send(200, f"method={self.command} GET={GET} POST={POST}", "text/plain; charset=utf-8")
        elif parts.path == "/logout/":
            self.send(302, "", headers=[("Location", "/")])                # 다른 주소로 가라는 응답
        elif parts.path == "/error/":
            self.send(500, "<h1>서버 오류</h1>")
        elif parts.path == "/check_email/":
            data = {"is_exists": GET.get("email") in MEMBERS}
            self.send(200, json.dumps(data), "application/json")
        elif parts.path == "/chart/chart_data/":
            counts = {}
            for name, addr in ADDRESSES:
                counts[addr] = counts.get(addr, 0) + 1
            rows = sorted(counts.items(), key=lambda x: -x[1])
            data = {"labels": [r[0] for r in rows], "data": [r[1] for r in rows]}
            self.send(200, json.dumps(data, ensure_ascii=False), "application/json; charset=utf-8")
        else:
            self.send(404, "<h1>페이지 없음</h1>")

    do_GET = handle_any
    do_POST = handle_any

    def log_message(self, *args):
        pass


def start():
    """서버를 켜고 주소(http://127.0.0.1:포트)를 돌려줍니다. 프로그램이 끝나면 함께 꺼집니다."""
    server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    return f"http://127.0.0.1:{server.server_port}"


if __name__ == "__main__":
    server = ThreadingHTTPServer(("127.0.0.1", 8000), Handler)
    print("http://127.0.0.1:8000/ 에서 실행 중 (끝내려면 Ctrl+C)")
    server.serve_forever()
