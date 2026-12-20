# 52권 · 10 실습 106 확인: 계획 파일을 만들어 여러분의 my_plan.py를 실행하고 출력을 비교
# 사용: py 106_make_it_check.py [파일.py]
import os
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
target = Path(sys.argv[1] if len(sys.argv) > 1 else "my_plan.py").resolve()
print("확인할 파일:", target.name)
if not target.exists():
    print("✘ 파일이 없습니다. README.md를 보고 my_plan.py를 먼저 만드세요.")
    sys.exit(1)
PLANS = [
    '{"action": ["move(\'red cube\')", "pick(\'red cube\')", "move(\'red box\')", "place(\'red box\')"], "response": "출발!"}',
    '{"action": ["move(\'green cube\')", "pick(\'green cube\')", "move(\'origin\')", "place(\'green box\')"], "response": "부엌으로"}',
    '{"action": ["pick(\'red cube\')", "place(\'red box\')"], "response": "아무데서나"}',
    "",
    '{"action": ["move(\'red cube\')", "pick(\'red cube\')", "move(\'blue cube\')", "pick(\'blue cube\')"], "response": "둘 다"}',
    '{"action": ["move(\'blue cube\')", "pick(\'blue cube\')"], "response": "집기만"}',
    '{"action": [], "response": "무엇을 넣을까요?"}',
    '{"action": ["move(\'kitchen\')"], "response": "네"}',
    '{"action": ["move(\'red box\')", "place(\'red box\')"], "response": "놓기만"}',
    '{"action": ["move(\'red cube\')", "pick(\'red cube\')", "move(\'red box\')", "place(\'red box\')", '
    '"move(\'blue cube\')", "pick(\'blue cube\')", "move(\'blue box\')", "place(\'blue box\')", "move(\'origin\')"], "response": "다 할게요"}',
    "빨간 큐브부터 갈게요",
]
(HERE / "_out").mkdir(exist_ok=True)
data = HERE / "_out" / "plans.txt"
data.write_text("\n".join(PLANS) + "\n", encoding="utf-8")
r = subprocess.run([sys.executable, str(target), str(data)], capture_output=True, timeout=60, cwd=HERE,
                   env={**os.environ, "PYTHONIOENCODING": "utf-8"}, stdin=subprocess.DEVNULL)
out = r.stdout.decode("utf-8", "replace").strip()
print("--- 여러분의 프로그램이 출력한 것 ---")
print(out or "(출력 없음)")
if r.returncode:
    print(r.stderr.decode("utf-8", "replace")[-600:])
print("---")
want = ["1: 좋음 이동 2번, 거리 1.29 m",
        "2: 틀림 place('green box') (green box 앞이 아님)",
        "3: 틀림 pick('red cube') (red cube 앞이 아님)",
        "4: 틀림 pick('blue cube') (이미 들고 있음)",
        "5: 틀림 끝 (blue cube를 든 채로 끝남)",
        "6: 할 일 없음",
        "7: 틀림 move('kitchen') (모르는 곳)",
        "8: 틀림 place('red box') (든 것이 없음)",
        "9: 좋음 이동 5번, 거리 4.53 m",
        "10: 읽을 수 없음",
        "좋음 2개, 틀림 7개"]
got = [ln.strip() for ln in out.splitlines() if ln.strip()]
checks = [("좋은 계획: 이동 횟수와 곧은 거리 합", [got[i] for i in (0, 8)] == [want[i] for i in (0, 8)] if len(got) > 8 else False),
          ("곳이 맞지 않음 (앞이 아님)", got[1:3] == want[1:3]),
          ("들고 있는 것 따라가기 (이미 들고 있음, 든 채로 끝남, 든 것이 없음)",
           [got[i] for i in (3, 4, 7)] == [want[i] for i in (3, 4, 7)] if len(got) > 7 else False),
          ("빈 줄 건너뛰기, 할 일 없음, 모르는 곳, 읽을 수 없음", [got[i] for i in (5, 6, 9)] == [want[i] for i in (5, 6, 9)] if len(got) > 9 else False),
          ("마지막 줄의 개수", got[-1:] == want[-1:]),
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
