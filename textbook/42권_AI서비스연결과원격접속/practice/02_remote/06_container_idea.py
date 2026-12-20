# 42권 · 10 실습 6 "다른 리눅스 안에서 명령 실행하기": 수업의 docker exec와 이 PC의 wsl 비교
# 로봇: PC --ssh--> 라즈베리파이(pi 계정) --docker exec--> 컨테이너 MentorPi(ubuntu 계정, ROS 2)
# 이 PC: Windows --wsl--> Ubuntu-24.04 (docker가 없어서, 같은 생각을 wsl로 확인)
import shlex

from wsl_lib import mask, wsl

course = "docker exec -it -u ubuntu -w /home/ubuntu MentorPi /bin/zsh"
parts = shlex.split(course)
print("수업 명령:", course)
for a, b in (("-it", "키보드 입력을 받는 터미널로"), ("-u ubuntu", "ubuntu 계정으로"),
             ("-w /home/ubuntu", "이 폴더에서 시작"), ("MentorPi", "컨테이너 이름"), ("/bin/zsh", "실행할 프로그램(셸)")):
    print(f"   {a:<16} {b}")
print()

print("PS> wsl -d Ubuntu-24.04 --cd /tmp --exec bash -c 'whoami; pwd; ...'")
print(mask(wsl('whoami; pwd; grep PRETTY /etc/os-release; echo "DISPLAY=[$DISPLAY]"', cwd="/tmp")).rstrip())
print()
print("SSH로만 들어온 터미널처럼 DISPLAY가 없으면:")
print(mask(wsl('env -u DISPLAY -u WAYLAND_DISPLAY bash -c \'echo "DISPLAY=[$DISPLAY]"\'')).rstrip())
