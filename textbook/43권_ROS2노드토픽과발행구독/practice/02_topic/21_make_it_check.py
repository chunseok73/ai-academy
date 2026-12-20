# 43권 · 10 실습 21 확인: 연습용 라이다를 켜고 my_scan_watch.py를 실행해 출력 줄을 검사
# 사용: py 21_make_it_check.py [파일.py]
import re
import sys
from pathlib import Path

from ros_lib import run, to_linux

target = Path(sys.argv[1] if len(sys.argv) > 1 else "my_scan_watch.py").resolve()
print("확인할 파일:", target.name)
if not target.exists():
    print("✘ 파일이 없습니다. README.md를 보고 my_scan_watch.py를 먼저 만드세요.")
    sys.exit(1)

out = run([f"timeout 20 python3 '{to_linux(target)}'; echo \"끝 코드 $?\""],
          bg=["python3 fake_scan.py"], wait=2.5, echo=False)
print("--- 실행 결과 ---")
print(out)
print("---")
rows = re.findall(r"가장 가까운 거리: ([\d.]+) m, 각도: (-?[\d.]+)도(.*)", out)
code = re.search(r"끝 코드 (\d+)", out)
checks = [("출력 줄 5개", len(rows) == 5),
          ("스스로 끝남 (끝 코드 0)", bool(code) and code.group(1) == "0"),
          ("거리는 0.30~1.00 m (못 잰 칸 0.0, 벽 2 m는 아님)", bool(rows) and all(0.29 <= float(d) <= 1.01 for d, _, _ in rows)),
          ("각도는 앞쪽 0도 근처 (±1.5도)", bool(rows) and all(abs(float(a)) <= 1.5 for _, a, _ in rows)),
          ("0.5 m보다 가까울 때만 멈춤!", bool(rows) and all(("멈춤" in rest) == (float(d) < 0.5) for d, _, rest in rows))]
for text, ok in checks:
    print(("✔ " if ok else "✘ ") + text)
passed = sum(ok for _, ok in checks)
print(f"결과: {passed}/{len(checks)}", "통과" if passed == len(checks) else "다시 확인")
