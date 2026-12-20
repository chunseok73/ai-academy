# 42권 · 36권과 같음(cwd 인자 추가) · Windows의 파이썬에서 WSL Ubuntu 명령을 실행하고 결과를 보여 주는 도우미
# (--exec: 리눅스 기본 셸을 거치지 않고 bash에 그대로 넘김)
# 여러분은 Ubuntu 창(시작 > Ubuntu)에 "$ " 뒤의 명령을 직접 입력하면 됩니다.
# 교재는 결과를 붙이려고 이 도우미가 wsl 명령으로 대신 실행합니다.
import os
import re
import shlex
import subprocess
from pathlib import Path

DISTRO = "Ubuntu-24.04"                    # wsl -l -v 에 보이는 이름
WORK = "/tmp/study_py_wsl"                 # 실습용 임시 폴더 (리눅스 쪽, 끝나면 지움)
ENV = dict(os.environ, WSL_UTF8="1")       # wsl.exe 자신의 메시지도 UTF-8로
_who = []


def wsl(script, timeout=120, cwd=None):
    """bash 스크립트 하나를 Ubuntu에서 실행하고 출력(글)을 돌려줌"""
    r = subprocess.run(["wsl", "-d", DISTRO] + (["--cd", cwd] if cwd else []) + ["--exec", "bash", "-c", script], capture_output=True,
                       env=ENV, stdin=subprocess.DEVNULL, timeout=timeout)
    return (r.stdout + r.stderr).decode("utf-8", "replace").replace("\r\n", "\n")


def to_linux(path):
    """Windows 경로 C:\\a\\b -> /mnt/c/a/b"""
    p = Path(path).resolve()
    return "/mnt/" + p.drive[0].lower() + p.as_posix()[2:]


def mask(text):
    """교재에 개인 정보가 나오지 않게: 사용자 이름, 컴퓨터 이름, 교재 폴더 위치를 가림"""
    if not _who:
        _who.extend(wsl("whoami; hostname").split()[:2])
    user, host = _who
    vol = Path(__file__).resolve().parents[2]
    text = text.replace(to_linux(vol), "/mnt/c/…/" + vol.name)
    text = text.replace(f"/home/{user}", "/home/user")
    text = re.sub(rf"\b{re.escape(user)}\b", "user", text)
    return re.sub(rf"\b{re.escape(host)}\b", "PC", text, flags=re.I)


def show(cmds, setup="", keep=False):
    """명령마다 '$ 명령'과 결과를 차례로 보여 줌. 한 bash에서 실행하므로 cd와 변수가 이어짐"""
    lines = [f"rm -rf {WORK}; mkdir -p {WORK}; cd {WORK}", setup]
    for c in cmds:
        lines += [f"echo {shlex.quote('$ ' + c)}", f"{{ {c} ; }} 2>&1"]
    if not keep:
        lines.append(f"cd /; rm -rf {WORK}")
    print(mask(wsl("\n".join(lines))).rstrip())
