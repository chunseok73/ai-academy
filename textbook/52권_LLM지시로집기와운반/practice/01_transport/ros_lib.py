# 52권 · 48권과 같은 실습 도우미: Windows의 파이썬에서 WSL Ubuntu-22.04의 ROS 2 Humble 명령을 실행하고 결과를 보여 줌
# 여러분은 Ubuntu-22.04 창에서 source ros_env.sh 를 한 번 한 뒤, "$ " 뒤의 명령을 직접 입력하면 됩니다.
# "(터미널 2) $ ..." 는 Ubuntu 창을 하나 더 열어(이 창도 source ros_env.sh) 켜 두는 프로그램입니다.
# 교재는 결과를 붙이려고 이 도우미가 한 bash 안에서 그 프로그램을 뒤에서 켰다가(&) 마지막에 끕니다(Ctrl+C와 같은 신호).
import os
import re
import shlex
import subprocess
from pathlib import Path

DISTRO = "Ubuntu-22.04"                     # ROS 2 Humble이 설치된 Ubuntu (wsl -l -v 에 보이는 이름)
HERE = Path(__file__).resolve().parent
LOGS = "/tmp/study_py_ros"                  # 뒤에서 켠 프로그램의 화면 기록 (끝나면 지움)
WS = "/tmp/study_py_ws"                     # 메시지 패키지를 빌드하는 작업 공간 (교재용, 끝나면 지움)
ENV = dict(os.environ, WSL_UTF8="1")
HIDE = (r"^.ros2run.|^\[INFO\] \[launch\]|process (started|has finished)|\[(map_server|map_io|rclcpp|lifecycle_manager)\]|"
        r"^\[ros2-[0-9]+\]")   # 켜 둔 프로그램의 화면에서 교재에 보이지 않을 줄 (지도 열기 기록 등)
_who = []


def to_linux(path):
    """Windows 경로 C:\\a\\b -> /mnt/c/a/b"""
    p = Path(path).resolve()
    return "/mnt/" + p.drive[0].lower() + p.as_posix()[2:]


def wsl(script, timeout=180):
    """이 폴더에서 ros_env.sh를 읽은 bash로 스크립트를 실행하고 출력(글)을 돌려줌"""
    head = (f"export STUDY_WS={WS}\n"                                  # 교재는 작업 공간을 /tmp에 (여러분은 ~/study_ws)
            f"cd {shlex.quote(to_linux(HERE))} && source ros_env.sh >/dev/null\n"
            "export PYTHONUNBUFFERED=1 QT_QPA_PLATFORM=offscreen\n"    # 출력 바로 쓰기, turtlesim 창은 화면 없이
            "export RCUTILS_CONSOLE_OUTPUT_FORMAT='[{severity}] [{name}]: {message}'\n")   # 교재에는 기록의 시각 숫자를 빼고 보임
    if "colcon build" in script:                                         # 처음부터 빌드하는 모습을 보이려고 비움
        head = f"rm -rf {WS}\n" + head
    elif (HERE / "study_transport_msgs").exists():                          # 메시지 패키지가 아직 없으면 먼저 빌드 (47권과 같음)
        head += ("if [ ! -f $STUDY_WS/install/setup.bash ]; then mkdir -p $STUDY_WS/src && cp -r study_transport_msgs $STUDY_WS/src/ "
                 "&& (cd $STUDY_WS && colcon build >/dev/null 2>&1); fi; source $STUDY_WS/install/setup.bash\n")
    r = subprocess.run(["wsl", "-d", DISTRO, "--exec", "bash", "-c", head + script], capture_output=True,
                       env=ENV, stdin=subprocess.DEVNULL, timeout=timeout)
    return (r.stdout + r.stderr).decode("utf-8", "replace").replace("\r\n", "\n")


def mask(text):
    """교재에 개인 정보가 나오지 않게: 사용자 이름, 컴퓨터 이름, 교재 폴더 위치를 가림. 매번 바뀌는 번호도 정리"""
    if not _who:
        _who.extend(subprocess.run(["wsl", "-d", DISTRO, "--exec", "bash", "-c", "whoami; hostname"], capture_output=True,
                                   env=ENV, stdin=subprocess.DEVNULL).stdout.decode().split()[:2])
    user, host = _who
    vol = HERE.parents[1]
    text = text.replace(to_linux(vol), "/mnt/c/…/" + vol.name)
    text = text.replace(f"/home/{user}", "/home/user")
    text = re.sub(rf"\b{re.escape(user)}\b", "user", text)
    text = re.sub(rf"\b{re.escape(host)}\b", "PC", text, flags=re.I)
    text = re.sub(r"_ros2cli_\d+", "_ros2cli_번호", text)                     # ros2 명령이 잠깐 만드는 노드 이름
    return re.sub(r"GID: [0-9a-f.]+", "GID: (매번 다른 번호)", text)


def script(cmds, bg=(), wait=2.0, bg_log=False, echo=True):
    """bg 프로그램을 켜 두고 cmds를 차례로 실행한 뒤 bg를 끄는 bash 스크립트"""
    q = shlex.quote
    lines = [f"rm -rf {LOGS}; mkdir -p {LOGS}", "ros2 daemon stop >/dev/null 2>&1", "PIDS=",
             "trap 'for p in $PIDS; do kill -KILL -- -$p 2>/dev/null; done' EXIT"]    # 도중에 멈춰도 남기지 않게
    for i, c in enumerate(bg, 2):
        if echo:
            lines.append(f"echo {q(f'(터미널 {i}) $ {c}')}")
        lines.append(f'setsid {c} > {LOGS}/bg{i}.log 2>&1 < /dev/null & PIDS="$PIDS $!"')
    if bg:
        lines.append(f"sleep {wait}")
    for c in cmds:
        if echo:
            lines.append(f"echo {q('$ ' + c)}")
        lines.append(f"{{ {c}\n}} 2>&1")                # 줄을 바꿔 닫아야 명령 끝의 # 주석이 }를 가리지 않음
    lines.append("for p in $PIDS; do kill -INT -- -$p 2>/dev/null; done; sleep 1; "
                 "for p in $PIDS; do kill -KILL -- -$p 2>/dev/null; done")
    if bg_log:
        for i, c in enumerate(bg, 2):
            lines += [f"echo {q(f'--- (터미널 {i})의 화면 ---')}", f"grep -v -E {q(HIDE)} {LOGS}/bg{i}.log"]
    lines += ["ros2 daemon stop >/dev/null 2>&1", f"rm -rf {LOGS}"]
    return "\n".join(lines)


def run(cmds, bg=(), wait=2.0, bg_log=False, echo=True, timeout=180):
    """실행 결과를 글로 돌려줌 (확인 스크립트용)"""
    return mask(wsl(script(cmds, bg, wait, bg_log, echo), timeout)).rstrip()


def show(cmds, bg=(), wait=2.0, bg_log=False):
    """명령마다 '$ 명령'과 결과를 차례로 보여 줌. 한 bash에서 실행하므로 변수가 이어짐"""
    print(run(cmds, bg, wait, bg_log))
