# 36권 · 8 실습 26 실행 권한과 sudo
from wsl_lib import show

show([
    "printf '#!/bin/bash\\necho \"안녕, $(uname -s)\"\\n' > hello.sh",
    "cat hello.sh",
    "ls -l hello.sh",
    "./hello.sh",
    "chmod +x hello.sh",
    "ls -l hello.sh",
    "./hello.sh",
    "bash hello.sh",
    "sudo -n apt update",
])
