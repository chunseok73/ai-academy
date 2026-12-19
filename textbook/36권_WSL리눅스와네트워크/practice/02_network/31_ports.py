# 36권 · 8 실습 31 이 PC에서 열려 있는 포트와, 이미 쓰는 포트
import socket

import psutil

KNOWN = {11434: "Ollama", 3306: "MariaDB", 8000: "FastAPI·Django", 8501: "Streamlit", 8765: "실습용"}
listen = [c for c in psutil.net_connections(kind="tcp") if c.status == psutil.CONN_LISTEN]
print(f"듣고(LISTEN) 있는 TCP 포트 {len(listen)}개 중 수업에 나온 포트")
for c in sorted(listen, key=lambda c: (c.laddr.port, c.laddr.ip)):
    if c.laddr.port in KNOWN:
        name = psutil.Process(c.pid).name() if c.pid else "?"
        who = "이 PC 안에서만" if c.laddr.ip in ("127.0.0.1", "::1") else "다른 PC에서도 (모든 주소)"
        print(f"  {c.laddr.ip:>9}:{c.laddr.port:<6} {KNOWN[c.laddr.port]:14} {name:12} -> {who}")
for port in (8000, 8501):
    if not any(c.laddr.port == port for c in listen):
        print(f"  {port}: 아무도 듣지 않음 ({KNOWN[port]}를 켜지 않음)")

print("\n같은 포트를 두 프로그램이 쓰려고 하면")
a = socket.socket()
a.bind(("127.0.0.1", 0))                 # 0 = 빈 포트를 아무거나
port = a.getsockname()[1]
a.listen()
b = socket.socket()
try:
    b.bind(("127.0.0.1", port))
except OSError as e:
    print(f"  {port}번 두 번째 bind -> OSError {e.errno}: 이미 사용 중인 포트")
finally:
    a.close()
    b.close()
