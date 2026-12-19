# 36권 · 8 실습 32 Windows <-> WSL 네트워크: 어느 쪽에서 어느 쪽으로 닿나
import subprocess
import time
import urllib.request

from wsl_lib import DISTRO, ENV, WORK, show, wsl

# (1) Ubuntu에서 웹 서버를 켜고(0.0.0.0:8765), Windows에서 localhost:8765로 접속
script = (f"rm -rf {WORK}; mkdir -p {WORK}; cd {WORK}; echo 'WSL 안의 서버입니다' > index.txt; "
          "timeout 30 python3 -m http.server 8765 --bind 0.0.0.0")
server = subprocess.Popen(["wsl", "-d", DISTRO, "--exec", "bash", "-c", script], env=ENV,
                          stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, stdin=subprocess.DEVNULL)
print("(1) Windows -> WSL: Ubuntu에서 python3 -m http.server 8765, Windows에서 접속")
for _ in range(30):
    time.sleep(0.5)
    try:
        r = urllib.request.urlopen("http://localhost:8765/index.txt", timeout=2)
        print(f"  http://localhost:8765/index.txt -> {r.status}, 내용: {r.read().decode().strip()}")
        break
    except OSError:
        pass
else:
    print("  접속 실패")
wsl("pkill -f 'http.server 8765'")
server.wait(timeout=30)

# (2) Ubuntu에서 Windows의 Ollama(127.0.0.1:11434)로 접속
print("\n(2) WSL -> Windows: Ubuntu에서 Windows의 Ollama로 접속")
show([
    "curl -s -m 3 http://localhost:11434/api/version; echo \" -> 끝 코드 $?\"",
    "WIN=$(ip route | awk '/default/{print $3}')",
    "curl -s -m 3 http://$WIN:11434/api/version; echo \" -> 끝 코드 $?\"",
])
