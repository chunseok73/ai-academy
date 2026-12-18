# 15권 · 연습 사이트 서버: practice/site 폴더를 내 PC 안의 웹 서버로 엽니다.
# 실제 사이트에 여러 번 요청하지 않고 Requests를 연습하기 위한 도우미입니다(직접 고칠 필요 없음).
import threading
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlsplit

SITE = Path(__file__).parent.parent / "site"


class Handler(SimpleHTTPRequestHandler):
    def translate_path(self, path):
        # price.html?page=2 처럼 page가 붙으면 price_2.html 파일을 보냅니다.
        parts = urlsplit(path)
        page = parse_qs(parts.query).get("page")
        if page and parts.path.endswith(".html"):
            path = parts.path[:-5] + f"_{page[0]}.html"
        return super().translate_path(path)

    def log_message(self, *args):
        pass                      # 요청 기록을 화면에 찍지 않음


def start():
    """연습 서버를 켜고 주소(http://127.0.0.1:포트)를 돌려줍니다. 프로그램이 끝나면 함께 꺼집니다."""
    server = ThreadingHTTPServer(("127.0.0.1", 0), partial(Handler, directory=str(SITE)))
    threading.Thread(target=server.serve_forever, daemon=True).start()
    return f"http://127.0.0.1:{server.server_port}"
