# 51권 · 10 실습 97 확인: 찾은 결과 파일을 만들어 여러분의 my_finder.py를 실행하고 출력을 비교
# 사용: py 97_make_it_check.py [파일.py]
import os
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
target = Path(sys.argv[1] if len(sys.argv) > 1 else "my_finder.py").resolve()
print("확인할 파일:", target.name)
if not target.exists():
    print("✘ 파일이 없습니다. README.md를 보고 my_finder.py를 먼저 만드세요.")
    sys.exit(1)
DETECTIONS = [
    '{"from": "color", "color": "red", "x": 200, "y": 240}',
    '{"from": "yolo", "name": "cup", "conf": 0.42, "box": [100, 100, 160, 180]}',
    '{"from": "yolo", "name": "sports ball", "conf": 0.81, "box": [400, 300, 462, 362]}',
    "",
    '{"from": "vlm", "label": "red cube", "box": [0.45, 0.43, 0.56, 0.58]}',
    '{"from": "vlm", "label": "green cube", "box": [809, 437, 889, 515], "size": [1036, 784]}',
    '{"from": "vlm", "label": "blue box", "box": [1100, 800, 1200, 900], "size": [1036, 784]}',
    '{"from": "lidar", "range": 1.2}',
    "빨간 큐브는 왼쪽에 있어요",
]
(HERE / "_out").mkdir(exist_ok=True)
data = HERE / "_out" / "detections.txt"
data.write_text("\n".join(DETECTIONS) + "\n", encoding="utf-8")
r = subprocess.run([sys.executable, str(target), str(data)], capture_output=True, timeout=60,
                   env={**os.environ, "PYTHONIOENCODING": "utf-8"}, stdin=subprocess.DEVNULL)
out = r.stdout.decode("utf-8", "replace").strip()
print("--- 여러분의 프로그램이 출력한 것 ---")
print(out or "(출력 없음)")
if r.returncode:
    print(r.stderr.decode("utf-8", "replace")[-600:])
print("---")
want = ["1: color red -> 가운데 (200, 240), 움직임 (-0.096, +0.000)",
        "2: 버림 yolo cup (확실한 정도 0.42)",
        "3: yolo sports ball -> 가운데 (431, 331), 움직임 (+0.089, +0.073)",
        "4: vlm red cube -> 가운데 (323, 242), 움직임 (+0.002, +0.002)",
        "5: vlm green cube -> 가운데 (524, 291), 움직임 (+0.163, +0.041)",
        "6: 버림 vlm blue box (그림 밖)",
        "7: 버림 (모르는 종류 lidar)",
        "8: 읽을 수 없음",
        "가장 가까운 것: 4 vlm red cube (거리 3.6 px)"]
got = [ln.strip() for ln in out.splitlines() if ln.strip()]
checks = [("color: x, y를 그대로 가운데로", got[:1] == want[:1]),
          ("yolo: 확실한 정도 0.5 미만은 버리고, 상자의 가운데", got[1:3] == want[1:3]),
          ("vlm: 0~1 비율과 보낸 크기(1036×784)의 픽셀을 640×480으로", got[3:5] == want[3:5]),
          ("버릴 것: 그림 밖, 모르는 종류, 읽을 수 없는 줄 (빈 줄은 세지 않음)", got[5:8] == want[5:8]),
          ("마지막 줄: 기준점(320, 240)에 가장 가까운 것", got[-1:] == want[-1:]),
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
