# 36권 · 8 실습 25 파일과 폴더 명령
from wsl_lib import show

show([
    "pwd",
    "mkdir -p project/data",
    "echo '챔버 온도 상한 125도' > project/memo.txt",
    "echo '소켓 접촉 저항 50mΩ 이하' >> project/memo.txt",
    "cat project/memo.txt",
    "cp project/memo.txt project/data/backup.txt",
    "mv project/data/backup.txt project/data/memo_old.txt",
    "ls -l project project/data",
    "wc -l project/memo.txt",
    "grep 소켓 project/memo.txt",
    "cat project/memo.txt | grep -c 도",
    "find project -name '*.txt'",
    "rm project/data/memo_old.txt",
    "rmdir project/data",
    "ls -a project",
])
