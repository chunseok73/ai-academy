# 42권 · 10-1 실습 도우미: Windows의 ssh, ssh-keygen을 실행하고, 교재에 개인 정보가 나오지 않게 가림
# 여러분은 PowerShell에 "PS> " 뒤의 명령을 직접 입력하면 됩니다.
import getpass
import os
import re
import shutil
import socket
import subprocess
from pathlib import Path

HERE = Path(__file__).resolve().parent
_win = Path(os.environ.get("SystemRoot", r"C:\Windows")) / "System32" / "OpenSSH"
SSH = str(_win / "ssh.exe") if (_win / "ssh.exe").exists() else (shutil.which("ssh") or "ssh")
KEYGEN = str(_win / "ssh-keygen.exe") if (_win / "ssh-keygen.exe").exists() else (shutil.which("ssh-keygen") or "ssh-keygen")


def mask(text):
    """사용자 이름, 컴퓨터 이름, 홈 폴더, 교재 폴더 위치를 가림"""
    text = text.replace(str(HERE.parents[1]), "…\\" + HERE.parents[1].name)
    text = text.replace(str(Path.home()), "C:\\Users\\<사용자>")
    for word, alias in ((getpass.getuser(), "<사용자>"), (socket.gethostname(), "<PC>")):
        text = re.sub(rf"\b{re.escape(word)}\b", alias, text, flags=re.I)
    return text


def unescape(text):
    """ssh는 한글 Windows 오류 글자를 \276\313 처럼 바이트 번호로 찍음 -> 다시 한글로"""
    def back(m):
        raw = bytes(int(x, 8) for x in m.group(0).split("\\")[1:])
        return raw.decode("cp949", "replace")
    return re.sub(r"(?:\\[0-7]{3})+", back, text)


def run(args, show=None, timeout=30):
    """명령을 실행하고  PS> 명령  과 결과를 보여 줌 (show: 화면에 보일 명령 글자)"""
    r = subprocess.run(args, capture_output=True, stdin=subprocess.DEVNULL, timeout=timeout, cwd=HERE)
    out = (r.stdout + r.stderr).decode("utf-8", "replace").replace("\r\n", "\n").rstrip()
    print("PS> " + (show or " ".join(Path(a).name if i == 0 else a for i, a in enumerate(args))))
    if out:
        print(mask(unescape(out)))
    return r.returncode, out
