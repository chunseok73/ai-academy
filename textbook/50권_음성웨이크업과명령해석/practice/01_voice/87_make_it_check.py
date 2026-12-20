# 50권 · 10 실습 87 확인: 답 파일을 만들어 여러분의 my_guard.py를 실행하고 출력을 비교
# 사용: py 87_make_it_check.py [파일.py]
import os
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
target = Path(sys.argv[1] if len(sys.argv) > 1 else "my_guard.py").resolve()
print("확인할 파일:", target.name)
if not target.exists():
    print("✘ 파일이 없습니다. README.md를 보고 my_guard.py를 먼저 만드세요.")
    sys.exit(1)
REPLIES = [
    '{"action": ["forward(1.0)", "turn_left(90)"], "response": "갑니다"}',
    "",
    "```json\n",
    "{'action': ['back(0.5)', \"track('red')\", 'forward(3)'], 'response': '네'}",
    '{"action": ["turn_right(45)", "spin(90)", "forward(x)", "forward(1, 2)", "forward(print(1) or 1)"], "response": "네"}',
    '{"action": [], "response": "춤은 못 춰요"}',
    "{\"action\": [\"turn_left(-90)\", \"turn_right(360)\"], \"response\": \"돌게요\"}",
]
(HERE / "_out").mkdir(exist_ok=True)
data = HERE / "_out" / "replies.txt"
data.write_text("\n".join(REPLIES) + "\n", encoding="utf-8")
r = subprocess.run([sys.executable, str(target), str(data)], capture_output=True, timeout=60,
                   env={**os.environ, "PYTHONIOENCODING": "utf-8"}, stdin=subprocess.DEVNULL)
out = r.stdout.decode("utf-8", "replace").strip()
print("--- 여러분의 프로그램이 출력한 것 ---")
print(out or "(출력 없음)")
if r.returncode:
    print(r.stderr.decode("utf-8", "replace")[-600:])
print("---")
want = ["1: 실행 forward(1.0) -> [0.2, 0.0, 0.0, 5.0]", "1: 실행 turn_left(90) -> [0.0, 0.0, 1.0, 1.57]",
        "2: 읽을 수 없음",
        "3: 실행 back(0.5) -> [-0.2, 0.0, 0.0, 2.5]", "3: 막음 track('red') (모르는 동작)", "3: 막음 forward(3) (범위 밖)",
        "4: 실행 turn_right(45) -> [0.0, 0.0, -1.0, 0.79]", "4: 막음 spin(90) (모르는 동작)", "4: 막음 forward(x) (모양이 틀림)",
        "4: 막음 forward(1, 2) (모양이 틀림)", "4: 막음 forward(print(1) or 1) (모양이 틀림)",
        '5: 동작 없음, 대답 "춤은 못 춰요"',
        "6: 막음 turn_left(-90) (모양이 틀림)", "6: 실행 turn_right(360) -> [0.0, 0.0, -1.0, 6.28]",
        "실행 5개, 막음 7개, 움직이는 시간 16.1초"]
got = [ln.strip() for ln in out.splitlines() if ln.strip()]
checks = [("빈 줄은 건너뛰고, 읽을 수 없는 줄을 알려 줌", got[2:3] == want[2:3]),
          ("실행할 것은 [x, y, z, t]로 (forward, back, turn_left, turn_right)",
           [g for g in got if "실행 " in g and "->" in g] == [w for w in want if "실행 " in w and "->" in w]),
          ("막을 것과 이유 (모양이 틀림, 모르는 동작, 범위 밖)", [g for g in got if "막음" in g and "개" not in g] == [w for w in want if "막음" in w and "개" not in w]),
          ("동작 없음과 마지막 합계 줄", got[-2:] == want[-2:] if len(got) >= 2 else False),
          ("모든 줄이 순서대로 같음", got == want)]
passed = 0
for name, ok in checks:
    passed += ok
    print("✔" if ok else "✘", name)
if got != want:
    for i, (g, w) in enumerate(zip(got + [""] * len(want), want)):
        if g != w:
            print(f"  처음 다른 줄 {i + 1}: 나와야 함 {w!r}, 나온 것 {g!r}")
            break
print(f"결과: {passed}/{len(checks)}", "통과" if passed == len(checks) else "다시 확인")
