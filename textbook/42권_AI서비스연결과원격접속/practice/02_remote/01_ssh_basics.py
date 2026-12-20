# 42권 · 10 실습 1 이 PC의 SSH 프로그램 확인 (Windows에 들어 있는 OpenSSH 클라이언트)
from remote_lib import SSH, KEYGEN, run
import os

run([SSH, "-V"], "ssh -V")
print()
print("ssh 파일 있음:", os.path.exists(SSH), "/ ssh-keygen 파일 있음:", os.path.exists(KEYGEN))
print()
# 수업 명령의 모양: ssh 사용자@주소  (로봇이 없으므로 실행은 하지 않고 나눠 보기만)
cmd = "ssh pi@192.168.1.101"
user, _, host = cmd.split()[1].partition("@")
print(f"{cmd}  ->  프로그램 ssh, 계정 {user}, 주소 {host}, 포트 22(적지 않으면 기본)")
