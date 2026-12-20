# 11 실습 46 · 실행 안내서(RUN.md)를 손으로 쓰지 않고, 단계 목록에서 만들면서 실제로 돌려 확인하기
# 안내서의 명령이 낡으면 다른 사람이 첫 줄에서 막힙니다. 돌려 본 단계에만 '확인함'을 붙입니다.
import datetime
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
PROJECT = HERE / "project"
OUT = HERE / "_out"
OUT.mkdir(exist_ok=True)

# (제목, 명령, 필요한 파일, 돌려 볼지, 출력에 있어야 할 글)
STEPS = [
    ("가상환경 만들기", "py -m venv .venv", [], False, None),
    ("가상환경 켜기", r".venv\Scripts\activate", [], False, None),
    ("패키지 설치", "pip install -r requirements.txt", ["requirements.txt"], False, None),
    ("설정 파일 만들기", "copy .env.example .env", [".env.example"], False, None),
    ("시험 돌리기", "py -m unittest discover -s tests -t .", ["tests"], True, "OK"),
    ("데모 돌리기", "py run_demo.py", ["run_demo.py"], True, "완료"),
]
WHY_NOT = {"가상환경 만들기": "11 실습 44에서 빈 가상환경으로 따로 확인",
           "가상환경 켜기": "켜는 것은 터미널 상태라 스크립트로 확인하지 않음",
           "패키지 설치": "인터넷에서 내려받으므로 이 교재에서는 돌리지 않음(이미 설치된 환경 사용)",
           "설정 파일 만들기": "지금 단계는 .env 없이도 기본값으로 돔"}

rows = []
for title, cmd, needs, run, expect in STEPS:
    lost = [n for n in needs if not (PROJECT / n).exists()]
    if lost:
        rows.append((title, cmd, f"파일 없음: {', '.join(lost)}"))
        continue
    if not run:
        rows.append((title, cmd, "안 돌림 - " + WHY_NOT[title]))
        continue
    args = [sys.executable, "-X", "utf8"] + cmd.split()[1:]          # 'py'를 지금 파이썬으로 바꿔 실행
    r = subprocess.run(args, cwd=PROJECT, capture_output=True, text=True, encoding="utf-8", timeout=120)
    last = (r.stdout + r.stderr).strip().splitlines()[-1]
    good = r.returncode == 0 and expect in last
    rows.append((title, cmd, ("확인함" if good else "실패") + f" - 마지막 줄: {last}"))

today = datetime.date.today().isoformat()
md = ["# 실행 안내 (RUN.md)", "", f"project 폴더에서 차례로 칩니다. 마지막 확인: {today}", ""]
for i, (title, cmd, state) in enumerate(rows, 1):
    md += [f"## {i}. {title}", "", "```", cmd, "```", "", f"- {state}", ""]
md += ["## 로봇에서 (이 PC에서는 확인 못 함)", "",
       "- 로봇 쪽 Nav2를 켠 뒤 positions.json의 좌표로 목표를 보냄(11 실습 45)", ""]
(OUT / "RUN.md").write_text("\n".join(md), encoding="utf-8")

for i, (title, cmd, state) in enumerate(rows, 1):
    print(f"{i}. {title:10} {cmd}\n     {state}")
bad = [r for r in rows if r[2].startswith(("실패", "파일 없음"))]
print(f"\n저장: _out/RUN.md, 문제 있는 단계 {len(bad)}개")
