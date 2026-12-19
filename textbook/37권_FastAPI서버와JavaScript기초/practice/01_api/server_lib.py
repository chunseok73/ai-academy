# 37권 · 실습 도우미: uvicorn 서버를 잠깐 켜고(127.0.0.1:8000), 끝나면 끈다
# 여러분은 터미널에서  python -m uvicorn api:app --port 8000  으로 켜고, 다른 창에서 실습 파일을 실행해도 됩니다.
import contextlib
import os
import re
import subprocess
import sys
import tempfile
import time

import requests

HERE = os.path.dirname(os.path.abspath(__file__))
PORT = int(os.environ.get("STUDY_API_PORT", "8000"))


class Server:
    def __init__(self, base, log):
        self.base = base
        self._log = log
        self._seen = 0

    def new_log(self):
        """서버(uvicorn)가 화면에 쓴 줄 가운데 아직 보여 주지 않은 줄 (접속한 쪽 포트 번호는 가림)"""
        self._log.seek(0)
        lines = self._log.read().decode("utf-8", "replace").splitlines()
        out = [re.sub(r"127\.0\.0\.1:\d+ -", "127.0.0.1:(포트) -", ln) for ln in lines[self._seen:]]
        self._seen = len(lines)
        return out

    def show_log(self, title="서버 화면"):
        lines = [ln for ln in self.new_log() if ln.strip()]
        print(f"  [{title}]")
        for ln in lines:
            print("   ", ln)


@contextlib.contextmanager
def start_server(app="api:app", env=None, wait="/docs", timeout=300):
    e = dict(os.environ, PYTHONUTF8="1", PYTHONIOENCODING="utf-8", **(env or {}))
    log = tempfile.TemporaryFile()
    p = subprocess.Popen([sys.executable, "-m", "uvicorn", app, "--host", "127.0.0.1", "--port", str(PORT)],
                         cwd=HERE, env=e, stdout=log, stderr=subprocess.STDOUT, stdin=subprocess.DEVNULL)
    base = f"http://127.0.0.1:{PORT}"
    try:
        t0 = time.time()
        while True:                      # 서버가 포트를 열 때까지 기다림
            if p.poll() is not None:
                log.seek(0)
                raise RuntimeError("서버가 켜지지 않았습니다:\n" + log.read().decode("utf-8", "replace"))
            try:
                requests.get(base + wait, timeout=timeout)
                break
            except requests.ConnectionError:
                if time.time() - t0 > 60:
                    raise
                time.sleep(0.3)
        yield Server(base, log)
    finally:
        p.terminate()
        p.wait(timeout=10)
        log.close()
