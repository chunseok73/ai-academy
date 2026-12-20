# 42권 · 10 실습 7 확인: python 07_fill_check.py [설정 파일]
# ssh -G 로 설정을 읽기만 함 (접속하지 않음)
import subprocess
import sys

from remote_lib import SSH, HERE

path = sys.argv[1] if len(sys.argv) > 1 else str(HERE / "07_fill_ssh_config")
r = subprocess.run([SSH, "-G", "-F", path, "robot-a"], capture_output=True, text=True)
if r.returncode != 0:
    msg = r.stderr.strip().splitlines()[-1] if r.stderr.strip() else "알 수 없는 오류"
    print("X 설정 파일을 읽지 못했습니다:", msg.split(":")[-1].strip())
    print("1개를 고치세요 (통과 0개)")
    sys.exit()
got = dict(line.split(" ", 1) for line in r.stdout.splitlines() if " " in line)
ok = ng = 0
for key, want in (("hostname", "192.168.1.120"), ("user", "pi"), ("port", "2222"), ("identityfile", "~/.ssh/study_robot_a")):
    same = got.get(key) == want
    ok, ng = (ok + 1, ng) if same else (ok, ng + 1)
    print("O" if same else "X", f"{key} 는 {want}")  # 틀린 값은 보이지 않음 (내 계정 이름이 나올 수 있어서)
print(f"성공: {ok}개 모두 통과" if ng == 0 else f"{ng}개를 고치세요 (통과 {ok}개)")
