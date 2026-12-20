# 46권 · 10 실습 53 확인: 정답을 아는 시험 녹음 두 개로 my_vad.py를 실행해 출력 비교
import re
import subprocess
import sys
from pathlib import Path

from sound_lib import OUT, make_talk

target = Path(sys.argv[1] if len(sys.argv) > 1 else "my_vad.py").resolve()
print("확인할 파일:", target.name)
if not target.exists():
    print("✘ 파일이 없습니다. README.md를 보고 my_vad.py를 먼저 만드세요.")
    sys.exit(1)

TESTS = {
    "check_a.wav": ([("잡음", 1.0, 0), ("말", 1.2, 0.05), ("잡음", 0.3, 0), ("말", 0.8, 0.012), ("잡음", 1.0, 0),
                     ("말", 0.6, 0.1), ("잡음", 1.0, 0)], ["1.0~3.3", "4.3~4.9"]),
    "check_b.wav": ([("잡음", 0.5, 0), ("탁", 0.2, 0.2), ("잡음", 1.5, 0), ("말", 2.0, 0.03), ("잡음", 0.4, 0),
                     ("말", 0.5, 0.03)], ["2.2~5.1"]),
}
passed = 0
for name, (parts, want) in TESTS.items():
    path = make_talk(OUT / name, parts, seed=3)
    r = subprocess.run([sys.executable, str(target), str(path)], capture_output=True, text=True, encoding="utf-8",
                       env={**__import__("os").environ, "PYTHONIOENCODING": "utf-8"}, timeout=60)
    out = (r.stdout + r.stderr).strip()
    got = re.findall(r"구간 \d+: (\d+\.\d)~(\d+\.\d)초", out)
    got = [f"{a}~{b}" for a, b in got]
    print(f"--- {name}: " + " / ".join(f"{p[0]} {p[1]}초" for p in parts))
    print(out or "(출력 없음)")
    ok = got == want
    passed += ok
    print(("✔ " if ok else "✘ ") + f"기대한 구간 {want}" + ("" if ok else f", 받은 구간 {got}"))
print(f"결과: {passed}/{len(TESTS)}", "통과" if passed == len(TESTS) else "다시 확인")
