# 24권 · WSGI 파일로 웹 서버를 잠깐 켜서 요청해 보기 (PythonAnywhere의 Reload 후 브라우저 확인을 흉내 냄)
# 사용법: py run_server_check.py WSGI파일 [--static /static/=폴더] [--log 오류기록파일] [주소 ...]
#   파이썬에 들어 있는 wsgiref 웹 서버를 빈 포트에 켜고, Host를 myid.pythonanywhere.com으로 요청한 뒤 끕니다.
#   --static: 웹 서버가 그 주소로 시작하는 요청을 Django 대신 폴더에서 바로 내보냄(Web 탭의 Static files)
#   --log: 서버가 남기는 오류(stderr)를 파일에 모음(Web 탭의 Error log)
import mimetypes
import re
import runpy
import sys
import threading
import urllib.error
import urllib.request
from pathlib import Path
from wsgiref.simple_server import WSGIRequestHandler, make_server

args = sys.argv[1:]
wsgi_file = Path(args.pop(0)).resolve()
static, log_file, paths = None, None, []
while args:
    a = args.pop(0)
    if a == "--static":
        url, _, folder = args.pop(0).partition("=")
        static = (url, Path(folder).resolve())
    elif a == "--log":
        log_file = Path(args.pop(0))
    else:
        paths.append(a)
paths = paths or ["/", "/static/css/site.css"]

old_err = sys.stderr
if log_file:
    sys.stderr = open(log_file, "a", encoding="utf-8")
app = runpy.run_path(str(wsgi_file))["application"]


def site(environ, start_response):
    path = environ.get("PATH_INFO", "")
    if static and path.startswith(static[0]):
        f = static[1] / path[len(static[0]):]
        if f.is_file():
            start_response("200 OK", [("Content-Type", mimetypes.guess_type(f.name)[0] or "application/octet-stream")])
            return [f.read_bytes()]
        start_response("404 Not Found", [("Content-Type", "text/plain")])
        return [b"static file not found"]
    return app(environ, start_response)


class QuietHandler(WSGIRequestHandler):
    def log_message(self, *a):            # 접근 기록(Access log)은 화면에 찍지 않음
        pass


server = make_server("127.0.0.1", 0, site, handler_class=QuietHandler)
threading.Thread(target=server.serve_forever, daemon=True).start()
port = server.server_address[1]
try:
    for p in paths:
        req = urllib.request.Request(f"http://127.0.0.1:{port}{p}", headers={"Host": "myid.pythonanywhere.com"})
        try:
            with urllib.request.urlopen(req, timeout=10) as r:
                code, body, ctype = r.status, r.read(), r.headers.get("Content-Type", "")
        except urllib.error.HTTPError as e:
            code, body, ctype = e.code, e.read(), e.headers.get("Content-Type", "")
        if "text/html" in ctype:
            text = re.sub(r"<[^>]+>", " ", body.decode("utf-8", "replace").split("<body>")[-1])
            info = " ".join(text.split())[:70]
        else:
            info = f"{ctype.split(';')[0]} {len(body)}바이트"
        print(f"{p:22} {code}  {info}")
finally:
    server.shutdown()
    if log_file:
        sys.stderr.close()
        sys.stderr = old_err
