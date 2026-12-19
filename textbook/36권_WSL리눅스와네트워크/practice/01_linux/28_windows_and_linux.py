# 36권 · 8 실습 28 Windows 파일을 Ubuntu에서: /mnt/c, 같은 파이썬 파일, 줄 끝 문자
import subprocess
import sys
from pathlib import Path

from wsl_lib import show, to_linux

here = Path(__file__).parent
print("PS> py hello_platform.py")
print(subprocess.run([sys.executable, "-X", "utf8", str(here / "hello_platform.py")], capture_output=True,
                     encoding="utf-8").stdout)

show([
    "ls --hide=__pycache__ $P",
    "python3 $P/hello_platform.py",
    "bash $P/windows_made.sh",
    "cat -A $P/windows_made.sh | tail -2",
    "sed 's/\\r$//' $P/windows_made.sh > fixed.sh",
    "bash fixed.sh",
], setup=f"P={to_linux(here)}")
