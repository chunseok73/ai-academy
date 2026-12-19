# 38권 · 실습 도우미: uvicorn 서버를 잠깐 켜고(127.0.0.1:8000) 끝나면 끈다 (37권과 같은 것)
# 여러분은 터미널에서  python -m uvicorn todo_api:app --port 8000  으로 켜고, 다른 창에서 node 파일을 실행해도 됩니다.
import contextlib
import os
import subprocess
import sys
import tempfile
import time

import requests

HERE = os.path.dirname(os.path.abspath(__file__))
PORT = int(os.environ.get("STUDY_API_PORT", "8000"))


@contextlib.contextmanager
def start_server(app="todo_api:app", env=None):
    e = dict(os.environ, PYTHONUTF8="1", **(env or {}))
    log = tempfile.TemporaryFile()
    p = subprocess.Popen([sys.executable, "-m", "uvicorn", app, "--host", "127.0.0.1", "--port", str(PORT)],
                         cwd=HERE, env=e, stdout=log, stderr=subprocess.STDOUT, stdin=subprocess.DEVNULL)
    base = f"http://127.0.0.1:{PORT}"
    try:
        t0 = time.time()
        while True:
            if p.poll() is not None:
                log.seek(0)
                raise RuntimeError("서버가 켜지지 않았습니다:\n" + log.read().decode("utf-8", "replace"))
            try:
                requests.get(base + "/docs", timeout=5)
                break
            except requests.ConnectionError:
                if time.time() - t0 > 60:
                    raise
                time.sleep(0.3)
        yield base
    finally:
        p.terminate()
        p.wait(timeout=10)
        log.close()


def node_with_server(script, env=None):
    """서버를 켠 채로  node script 주소  를 실행하고 출력을 그대로 보여 줌"""
    with start_server(env=env) as base:
        r = subprocess.run(["node", script, base], cwd=HERE, capture_output=True, timeout=120)
        print((r.stdout + r.stderr).decode("utf-8", "replace").rstrip())
