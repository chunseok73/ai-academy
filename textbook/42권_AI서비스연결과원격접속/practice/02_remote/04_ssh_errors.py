# 42권 · 10 실습 4 접속이 안 될 때 ssh가 보여 주는 메시지 세 가지 (로봇 없이 일부러 실패시키기)
# BatchMode=yes: 비밀번호를 묻지 않고 바로 끝냄 (교재 실행용)
from remote_lib import SSH, run

for alias, note in (("study-refused", "주소에는 닿았지만 22번 포트에 SSH 서버가 없음"),
                    ("study-timeout", "주소까지 가는 길이 없거나 꺼져 있음 (3초 기다림)"),
                    ("landerpi-wrong.invalid", "이름을 주소로 바꿀 수 없음 (설정 파일에 없는 이름)")):
    code, out = run([SSH, "-F", "ssh_config", "-o", "BatchMode=yes", alias, "exit"],
                    f"ssh -F ssh_config -o BatchMode=yes {alias} exit", timeout=20)
    print(f"   끝 코드 {code} : {note}")
    print()
