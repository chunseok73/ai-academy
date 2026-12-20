# 51권 · 10 실습 97 해답 예: my_finder.py
# 세 가지 방법(color, yolo, vlm)의 결과를 같은 640×480 픽셀로 맞추고, 집기 기준점에 가장 가까운 것을 고름
import json
import math
import sys
from pathlib import Path

W, H = 640, 480
PICK, P = (320, 240), 0.0008
MIN_CONF = 0.5


def center_of(d):
    """돌려줌: (이름, (가운데 x, y)) 또는 (이름, 버리는 이유 글)"""
    kind = d.get("from")
    if kind == "color":
        return d["color"], (d["x"], d["y"])
    if kind == "yolo":
        if d["conf"] < MIN_CONF:
            return d["name"], f"확실한 정도 {d['conf']}"
        x1, y1, x2, y2 = d["box"]
    elif kind == "vlm":
        b = d["box"]
        if max(b) <= 1.0:                                   # 0~1 비율
            x1, y1, x2, y2 = b[0] * W, b[1] * H, b[2] * W, b[3] * H
        else:                                               # 보낸 그림 크기의 픽셀
            sw, sh = d.get("size", (W, H))
            x1, y1, x2, y2 = b[0] * W / sw, b[1] * H / sh, b[2] * W / sw, b[3] * H / sh
        return d["label"], (round((x1 + x2) / 2), round((y1 + y2) / 2))
    else:
        return None, f"모르는 종류 {kind}"
    return d["name"], (round((x1 + x2) / 2), round((y1 + y2) / 2))


lines = [ln for ln in Path(sys.argv[1]).read_text(encoding="utf-8").splitlines() if ln.strip()]
best = None
for i, ln in enumerate(lines, 1):
    try:
        d = json.loads(ln)
    except ValueError:
        print(f"{i}: 읽을 수 없음")
        continue
    name, c = center_of(d)
    if name is None:
        print(f"{i}: 버림 ({c})")
        continue
    if isinstance(c, str):
        print(f"{i}: 버림 {d['from']} {name} ({c})")
        continue
    if not (0 <= c[0] < W and 0 <= c[1] < H):
        print(f"{i}: 버림 {d['from']} {name} (그림 밖)")
        continue
    dx, dy = c[0] - PICK[0], c[1] - PICK[1]
    print(f"{i}: {d['from']} {name} -> 가운데 ({c[0]}, {c[1]}), 움직임 ({dx * P:+.3f}, {dy * P:+.3f})")
    dist = math.hypot(dx, dy)
    if best is None or dist < best[0]:
        best = (dist, f"{i} {d['from']} {name}")
print(f"가장 가까운 것: {best[1]} (거리 {best[0]:.1f} px)" if best else "찾은 것 없음")
