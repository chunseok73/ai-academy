# 11 실습 42 · 실행 환경 기록: 이 PC에서 무엇이 어떤 버전으로 돌았는지 ENVIRONMENT.md로 남기기
# 컴퓨터 이름, 사용자 폴더 경로, 비밀 값은 적지 않습니다.
import json
import platform
import socket
import sys
import urllib.request
from importlib.metadata import PackageNotFoundError, version
from pathlib import Path

PACKAGES = ["fastapi", "pydantic", "httpx", "python-dotenv", "uvicorn", "PyMySQL", "matplotlib", "networkx"]
OUT = Path(__file__).with_name("_out")
OUT.mkdir(exist_ok=True)


def ver(name):
    try:
        return version(name)
    except PackageNotFoundError:
        return "없음"


def ollama_models():
    try:
        with urllib.request.urlopen("http://localhost:11434/api/tags", timeout=3) as r:
            return sorted(m["name"] for m in json.load(r)["models"])
    except OSError:
        return ["(Ollama가 꺼져 있음)"]


def port_open(port):
    with socket.socket() as s:
        s.settimeout(1)
        return s.connect_ex(("localhost", port)) == 0


lines = ["# 실행 환경 (ENVIRONMENT.md)", "",
         f"- 운영체제: {platform.system()} {platform.release()} ({platform.machine()})",
         f"- 파이썬: {platform.python_version()} ({platform.python_implementation()})",
         f"- 가상환경 사용: {sys.prefix != sys.base_prefix}",
         "", "## 파이썬 패키지", ""]
lines += [f"- {p}: {ver(p)}" for p in PACKAGES]
lines += ["", "## 기다리는 서버", "",
          f"- MariaDB(3306) 열림: {port_open(3306)}",
          f"- Ollama(11434) 열림: {port_open(11434)}",
          "- Ollama 모델: " + ", ".join(ollama_models()),
          "", "## 이 PC에서 확인하지 못한 것", "",
          "- 로봇(Raspberry Pi, ROS 2 Humble, Nav2): 로봇의 버전은 로봇에서 따로 기록"]
text = "\n".join(lines) + "\n"
home = str(Path.home())
assert home not in text and platform.node() not in text, "개인 경로나 컴퓨터 이름이 들어감"
(OUT / "ENVIRONMENT.md").write_text(text, encoding="utf-8")
snap = {"os": f"{platform.system()} {platform.release()}", "python": platform.python_version(),
        "packages": {p: ver(p) for p in PACKAGES},
        "ports": {"3306": port_open(3306), "11434": port_open(11434)}}
(OUT / "env.json").write_text(json.dumps(snap, ensure_ascii=False, indent=1), encoding="utf-8")
print(text)
print("저장: _out/ENVIRONMENT.md (컴퓨터 이름과 사용자 폴더가 없는지 검사 통과)")
print("저장: _out/env.json (같은 내용을 프로그램이 읽기 좋게, 11 실습 49에서 비교에 씀)")
