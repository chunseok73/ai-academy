# 36권 · 8 실습 24 WSL과 Ubuntu 확인 (수업 10/14의 wsl --version, wsl -l -v, lsb_release -a)
import subprocess

from wsl_lib import ENV, show

for cmd in (["wsl", "--version"], ["wsl", "-l", "-v"]):          # Windows(PowerShell)에서 치는 명령
    print("PS> " + " ".join(cmd))
    out = subprocess.run(cmd, capture_output=True, env=ENV).stdout.decode("utf-8", "replace")
    print(out.replace("\r", "").strip(), "\n")

show(["lsb_release -a", "uname -r", "whoami", "pwd", "cd ~", "pwd", "echo $SHELL"])   # Ubuntu에서 치는 명령
