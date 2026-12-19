# 36권 · 8 실습 27 자원, 프로세스, 서비스 (수업 10/14의 free -h, nproc, systemctl)
from wsl_lib import show

show([
    "nproc",
    "free -h",
    "df -h / | tail -1",
    "ps aux --sort=-%mem | head -4",
    "top -b -n 1 | head -5",
    "cat /etc/wsl.conf",
    "systemctl is-system-running",
    "systemctl list-units --type=service --state=running --no-pager | head -6",
    "systemctl is-active cron",
    "systemctl is-active ollama",
])
