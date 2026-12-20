# 11 실습 38 · 출발 전 점검: 로봇이나 서버를 켜기 전에 1초 안에 확인할 수 있는 것부터
# 수업 12/03: "python3 -m py_compile 파일 && echo OK", "print(bool(c.llm_api_key))"처럼 값은 보이지 않고 있는지만
import py_compile
import socket
from pathlib import Path
from urllib.parse import urlparse

from dotenv import dotenv_values

HERE = Path(__file__).parent
ok_all = True

print("[1] 문법 검사(py_compile): 실행하지 않고 문법과 들여쓰기만")
for p in sorted(HERE.glob("mvp/*.py")) + sorted(HERE.glob("tests/*.py")):
    try:
        py_compile.compile(str(p), doraise=True, cfile=str(HERE / "_out" / (p.name + "c")))
        print(f"  OK  {p.relative_to(HERE).as_posix()}")
    except py_compile.PyCompileError as e:
        ok_all = False
        print(f"  오류 {p.relative_to(HERE).as_posix()}: {e.msg.splitlines()[-1]}")

print("\n[2] 설정(.env): 값은 보이지 않고 '있는지'만")
env_path = HERE / ".env"
env = dotenv_values(env_path if env_path.exists() else HERE / ".env.example")
print(f"  읽은 파일: {'.env' if env_path.exists() else '.env.example (.env가 아직 없음)'}")
for key in ("OLLAMA_URL", "LLM_MODEL", "DB_HOST", "DB_PORT", "OPENAI_API_KEY"):
    print(f"  {key:15} 있음: {bool(env.get(key))}")

print("\n[3] 기다리는 서버가 켜져 있나(포트만 두드려 봄)")
url = urlparse(env.get("OLLAMA_URL") or "http://localhost:11434")
for name, host, port in [("Ollama", url.hostname, url.port), ("MariaDB", env.get("DB_HOST"), int(env.get("DB_PORT") or 3306))]:
    with socket.socket() as s:
        s.settimeout(1)
        up = s.connect_ex((host, port)) == 0
    ok_all &= up
    print(f"  {name:8} {host}:{port} {'열림' if up else '닫힘'}")

print("\n점검 결과:", "모두 OK -> 켜도 됨" if ok_all else "고칠 것이 있음")
