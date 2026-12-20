# 42권 · 10 실습 2 접속 설정 파일 읽기: ssh -G 는 접속하지 않고 "이 이름이면 이렇게 접속하겠다"만 보여 줌
import getpass
import subprocess

from remote_lib import SSH

KEYS = ("host", "user", "hostname", "port", "identityfile", "connecttimeout", "stricthostkeychecking")


def resolved(name):
    r = subprocess.run([SSH, "-G", "-F", "ssh_config", name], capture_output=True, text=True)
    return [line.split(" ", 1) for line in r.stdout.splitlines() if " " in line]


for alias in ("landerpi", "team1-robot"):
    print(f"PS> ssh -G -F ssh_config {alias}   (중요한 줄만)")
    ids = [v for k, v in resolved(alias) if k == "identityfile"]
    for key, value in resolved(alias):
        if key in KEYS and key != "identityfile":
            print(f"    {key} {value}")
    print("    identityfile", ids[0], f"(외 기본 열쇠 이름 {len(ids) - 1}개)" if len(ids) > 1 else "")
    print()

# 설정에 없는 이름은? 주소 = 그 이름 그대로, 계정 = 이 PC의 내 계정 이름
got = dict(resolved("192.168.1.101"))
print("PS> ssh -G -F ssh_config 192.168.1.101   (Host 설정이 없는 경우)")
print("    hostname", got["hostname"])
print("    user", "(이 PC의 내 계정 이름)" if got["user"].lower() == getpass.getuser().lower() else got["user"])
print("    port", got["port"])
