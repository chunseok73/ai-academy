# 47권 · 10 실습 61 확인: 빨리 닳는 연습용 보드와 여러분의 노드를 켜고, 보드가 받은 명령을 검사
# 사용: py 61_make_it_check.py [파일.py]
import csv
import sys
from pathlib import Path

from ros_lib import HERE, run, to_linux

target = Path(sys.argv[1] if len(sys.argv) > 1 else "my_battery_light.py").resolve()
print("확인할 파일:", target.name)
if not target.exists():
    print("✘ 파일이 없습니다. README.md를 보고 my_battery_light.py를 먼저 만드세요.")
    sys.exit(1)
csv_path = HERE / "_out" / "check.csv"
csv_path.unlink(missing_ok=True)
out = run(["sleep 12"], bg=["python3 fake_board.py --ros-args -p start_mv:=7900 -p drain:=100.0 -p battery_hz:=5.0 -p out:=check",
                            f"python3 '{to_linux(target)}'"], wait=1.0, bg_log=True, echo=False)
_, _, mine = out.partition("--- (터미널 3)의 화면 ---")
print("--- 여러분의 노드가 출력한 것 ---")
print(mine.strip() or "(출력 없음)")
if not csv_path.exists():
    print("✘ 보드 기록이 없습니다.")
    sys.exit(1)
with open(csv_path, encoding="utf-8") as f:
    rows = list(csv.DictReader(f))
NAMES = {(0, 255, 0): "초록", (255, 255, 0): "노랑", (255, 0, 0): "빨강"}
changes = []                                           # (색, 그때 보드 전압) - index 1과 2를 한 명령으로 받은 것만 묶음
for k in range(0, len(rows)):
    r = rows[k]
    if r["kind"] == "rgb" and r["a"] == "1":
        c1 = (int(r["b"]), int(r["c"]), int(r["d"]))
        nxt = rows[k + 1] if k + 1 < len(rows) else None
        same = nxt is not None and nxt["kind"] == "rgb" and nxt["a"] == "2" and (int(nxt["b"]), int(nxt["c"]), int(nxt["d"])) == c1
        changes.append((NAMES.get(c1, str(c1)) if same else "1, 2번이 다름", int(r["mv"])))
buzz = [r for r in rows if r["kind"] == "buzzer"]
print("--- 보드가 받은 명령 ---")
for name, mv in changes:
    print(f"RGB {name} (그때 보드 전압 {mv} mV)")
for r in buzz:
    print(f"부저 {r['a']}Hz {r['b']}초 {r['c']}초 × {r['d']}번 (그때 보드 전압 {r['mv']} mV)")
print("---")
colors = [c for c, _ in changes]
mv_of = dict((c, mv) for c, mv in changes)
checks = [
    ("RGB 명령이 색이 바뀔 때만, 초록 > 노랑 > 빨강 순서로 3번", colors == ["초록", "노랑", "빨강"]),
    ("노랑으로 바뀐 때가 7600 mV 근처 (평균 때문에 조금 늦음: 7350~7650)", 7350 <= mv_of.get("노랑", 0) <= 7650),
    ("빨강으로 바뀐 때가 7000 mV 근처 (6750~7050)", 6750 <= mv_of.get("빨강", 0) <= 7050),
    ("부저는 한 번, 1900 Hz 0.1초 0.1초 3번",
     len(buzz) == 1 and (buzz[0]["a"], float(buzz[0]["b"]), float(buzz[0]["c"]), buzz[0]["d"]) == ("1900", 0.1, 0.1, "3")),
    ("색이 바뀔 때마다 '색: ...' 한 줄", [ln.split("(")[0].replace("색:", "").strip() for ln in mine.splitlines() if ln.strip().startswith("색:")] == ["초록", "노랑", "빨강"]),
]
for text, ok in checks:
    print(("✔ " if ok else "✘ ") + text)
passed = sum(ok for _, ok in checks)
print(f"결과: {passed}/{len(checks)}", "통과" if passed == len(checks) else "다시 확인")
