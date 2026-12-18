# 23권 · 5 실습 28 runserver가 정적 파일(css)을 내보내는지 개발·배포 설정에서 비교
# 사용법: pj_deploy 폴더에서  py static_check.py
#   빈 포트에 runserver를 잠깐 켜서 / 와 /static/css/site.css 를 요청한 뒤 끕니다(두 번).
import os
import socket
import subprocess
import sys
import time
import urllib.error
import urllib.request


def free_port():
    with socket.socket() as s:
        s.bind(("127.0.0.1", 0))
        return s.getsockname()[1]


def fetch(port, path, host):
    req = urllib.request.Request(f"http://127.0.0.1:{port}{path}", headers={"Host": host})
    try:
        with urllib.request.urlopen(req, timeout=5) as r:
            return r.status
    except urllib.error.HTTPError as e:
        return e.code


for mode in ["개발", "배포"]:
    env = dict(os.environ)
    host = "127.0.0.1"
    if mode == "배포":
        env["DEPLOY"] = "True"
        env["DJANGO_SECRET_KEY"] = "practice-only-secret-key-not-for-real-use-0123456789"
        host = "myid.pythonanywhere.com"
    port = free_port()
    p = subprocess.Popen([sys.executable, "manage.py", "runserver", f"127.0.0.1:{port}", "--noreload"],
                         env=env, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    try:
        for _ in range(50):
            try:
                with socket.create_connection(("127.0.0.1", port), timeout=0.2):
                    break
            except OSError:
                time.sleep(0.2)
        print(f"[{mode}] /  ->", fetch(port, "/", host), "  /static/css/site.css ->", fetch(port, "/static/css/site.css", host))
    finally:
        p.terminate()
        p.wait()
