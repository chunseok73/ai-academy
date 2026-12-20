# 11 실습 47 · LLM에게 README 초안을 맡기고, 그대로 믿지 않고 검사하기
# 프로젝트 사실(파일, 명령, 버전)을 함께 주고 쓰게 한 뒤, 필요한 절이 있는지와
# 코드 블록의 명령이 실제로 있는 명령인지(지어낸 명령이 없는지) 확인합니다.
import re
from pathlib import Path

from llm_lib import ask_llm

HERE = Path(__file__).resolve().parent
PROJECT = HERE / "project"
REAL_COMMANDS = ["py -m venv .venv", r".venv\Scripts\activate", "pip install -r requirements.txt",
                 "copy .env.example .env", "py -m unittest discover -s tests -t .", "py run_demo.py"]
NEED_SECTIONS = ["설치", "실행", "시험", "설정"]

facts = "\n".join([
    "프로젝트: 말로 시킨 물건을 로봇이 가져오는 관제 서버의 걷는 뼈대 (FastAPI)",
    "폴더: " + ", ".join(sorted(p.name for p in PROJECT.iterdir() if not p.name.startswith("__"))),
    "requirements.txt:\n" + (PROJECT / "requirements.txt").read_text(encoding="utf-8"),
    "실제로 쓰는 명령(이것만 씀):\n" + "\n".join(REAL_COMMANDS),
    "주의: .env는 깃에 올리지 않음. 로봇 없이도 가짜 로봇으로 돌아감.",
])
system = ("너는 한국어 기술 문서 작성자다. 주어진 사실만 써서 README.md를 마크다운으로 써라. "
          "절 제목은 '## 설치', '## 설정', '## 실행', '## 시험'을 꼭 넣어라. 명령은 ``` 블록 안에 넣어라.")
text, sec = ask_llm(system, facts)
(HERE / "_out").mkdir(exist_ok=True)
(HERE / "_out" / "README_draft.md").write_text(text, encoding="utf-8")
print(f"초안 {len(text.splitlines())}줄, {sec:.0f}초 걸림 -> _out/README_draft.md\n")
print("\n".join(text.splitlines()[:14]) + "\n  ...(생략)\n")

heads = [h.strip() for h in re.findall(r"^#+\s*(.+)$", text, re.M)]
print("[1] 필요한 절")
for s in NEED_SECTIONS:
    print(f"  {s:4} {'있음' if any(s in h for h in heads) else '없음'}")

blocks = re.findall(r"```[^\n]*\n(.*?)```", text, re.S)
cmds = [line.strip() for b in blocks for line in b.splitlines()
        if line.strip() and not line.strip().startswith(("#", "//"))]
print(f"\n[2] 코드 블록 안 명령 {len(cmds)}개")
invented = [c for c in cmds if c not in REAL_COMMANDS]
for c in cmds:
    print(f"  {'실제' if c in REAL_COMMANDS else '확인 필요'}  {c}")
missing = [c for c in REAL_COMMANDS if c not in cmds]
print(f"\n지어냈거나 바꾼 명령 {len(invented)}개, 빠뜨린 명령 {len(missing)}개")
for c in missing:
    print("  빠짐:", c)
