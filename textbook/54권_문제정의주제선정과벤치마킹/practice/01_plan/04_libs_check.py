# 11 실습 4 · 기술 검토: 물류 시나리오에 필요한 기능마다 쓸 라이브러리가 이 PC에 있는지 확인 (수업 12/15 "관련 libs 찾기")
# 인터넷에 묻지 않고 이 PC에 설치된 것만 봅니다: 파이썬 패키지, WSL Ubuntu-22.04의 ROS 2 패키지, Ollama 모델, DB 포트
import json
import socket
import subprocess
import urllib.request
from importlib.metadata import PackageNotFoundError, version

NEEDS = [  # (기능, 종류, 이름, 배운 권)
    ("관제 웹 API", "py", "fastapi", "37·40권"),
    ("관제 웹 서버", "py", "uvicorn", "37권"),
    ("관제 웹(다른 방법)", "py", "Django", "17~20권"),
    ("DB 연결", "py", "PyMySQL", "12권"),
    ("DB 연결(ORM)", "py", "SQLAlchemy", "13권"),
    ("기록 분석·그래프", "py", "pandas", "13~14권"),
    ("기록 분석·그래프", "py", "matplotlib", "15권"),
    ("카메라 영상", "py", "opencv-python", "51권"),
    ("물건 인식", "py", "ultralytics", "51권"),
    ("LLM 연결", "py", "langchain", "30·33권"),
    ("문서 검색", "py", "chromadb", "35권"),
    ("ROS 2 노드", "ros", "rclpy", "43권"),
    ("지도 만들기", "ros", "slam_toolbox", "48권"),
    ("지도 열기", "ros", "nav2_map_server", "48·49권"),
    ("길 찾기(Nav2 전체)", "ros", "nav2_bringup", "49권(△)"),
    ("위치 추정", "ros", "nav2_amcl", "49권(△)"),
    ("좌표 변환", "ros", "tf2_ros", "44·49권"),
    ("카메라 -> ROS", "ros", "cv_bridge", "45권"),
    ("시뮬레이터 연결", "ros", "ros_gz_bridge", "53권"),
    ("말 -> 할 일", "ollama", "qwen2.5:7b-instruct-q4_K_M", "50·52권"),
    ("그림 보고 말하기", "ollama", "qwen2.5vl:3b", "51권"),
    ("DB 서버", "port", "3306", "7~10권"),
]


def ros_packages(names):
    """WSL의 ROS 2에서 패키지마다 있는지 한 번에 확인 (ros2 pkg prefix)"""
    cmd = "source /opt/ros/humble/setup.bash; " + "; ".join(
        f"ros2 pkg prefix {n} >/dev/null 2>&1 && echo {n}" for n in names)
    r = subprocess.run(["wsl", "-d", "Ubuntu-22.04", "--exec", "bash", "-c", cmd], capture_output=True,
                       stdin=subprocess.DEVNULL, timeout=120)
    return set(r.stdout.decode().split())


def ollama_models():
    try:
        with urllib.request.urlopen("http://127.0.0.1:11434/api/tags", timeout=5) as r:
            return {m["name"] for m in json.load(r)["models"]}
    except OSError:
        return set()


ros = ros_packages([n for _, k, n, _ in NEEDS if k == "ros"])
models = ollama_models()
missing = []
print(f"{'기능':20} {'이름':30} {'이 PC':14} 배운 곳")
for need, kind, name, where in NEEDS:
    if kind == "py":
        try:
            state = "있음 " + version(name)
        except PackageNotFoundError:
            state = "없음"
    elif kind == "ros":
        state = "있음" if name in ros else "없음"
    elif kind == "ollama":
        state = "있음" if name in models else "없음"
    else:
        with socket.socket() as s:
            s.settimeout(1)
            state = "열려 있음" if s.connect_ex(("127.0.0.1", int(name))) == 0 else "닫혀 있음"
    if state.startswith(("없음", "닫혀")):
        missing.append(f"{need}({name})")
    print(f"{need:20} {name:30} {state:14} {where}")
print(f"\n이 PC에 없는 것 {len(missing)}가지:", ", ".join(missing) if missing else "없음")
