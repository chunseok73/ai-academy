# 52권 · 연습용 집기 정렬 모형 (수업 12/01 automatic_pick의 "색 추적으로 바퀴가 접근·정렬", 12/02·12/03에 고친 값)
# 카메라 속 물체의 세로 픽셀 y가 기준점(pick_stop_pixel_coordinate)의 y에 오도록 바퀴를 앞뒤로 움직임
#   속도 = P × (기준 y - 보이는 y)   (수업 linear_pid, 0.1 m/s를 넘지 않게 자름)
#   |기준 y - 보이는 y| <= d_y 가 HOLD번 이어지면 멈추고 팔을 내림
# 진짜 로봇처럼 (1) 카메라 영상이 조금 늦게 오고(LATENCY), (2) 바퀴가 바로 서지 못하고(TAU), (3) 픽셀이 흔들림(NOISE)
# 이 모형의 숫자는 교재가 정한 것입니다. 실제 로봇의 값과 다릅니다.
import numpy as np

RATE = 15                    # 1초에 15장 (수업 color_detect 약 14.7 Hz)
LATENCY = 4                  # 영상이 4장(약 0.27초) 늦게 도착
TAU = 0.6                    # 속도가 명령의 63%까지 따라가는 데 0.6초 (무게 때문에 바로 서지 못함)
NOISE = 5.0                  # 픽셀 흔들림 (표준편차)
HOLD = 3                     # 범위 안이 3장 이어지면 멈춤
V_MAX = 0.1                  # 수업 automatic_pick 직진 속도 한계 0.1 m/s
GRAB = (0.38, 0.42)          # 팔이 큐브를 잡을 수 있는 거리 (m)
DROP = (0.30, 0.50)          # 상자에 놓을 수 있는 거리 (넓음)


def pixel_y(d):
    """물체까지 거리 d(m) -> 화면 세로 픽셀 y. 가까울수록 아래(y가 큼). 0.40 m가 화면 가운데 240"""
    return 520 - 700 * d


def distance_of(y):
    return (520 - y) / 700


def approach(P=0.0008, d_y=15, stop_y=240, d0=0.62, seed=0, limit=20.0):
    """돌려줌: {"ok", "time", "final", "log": [(초, 보인 y, 실제 거리, 속도)]}
    ok: 멈춘 뒤 거리가 GRAB 안이면 True. 시간 안에 못 멈추면 time=None"""
    rng = np.random.default_rng(seed)
    dt = 1 / RATE
    d, v, seen, inside, stopped = d0, 0.0, [], 0, None
    log = []
    for k in range(int(limit * RATE)):
        seen.append(pixel_y(d) + rng.normal(0, NOISE))
        y = seen[max(0, len(seen) - 1 - LATENCY)]                # 노드가 지금 보는 것은 조금 전의 영상
        err = stop_y - y
        if stopped is None:
            inside = inside + 1 if abs(err) <= d_y else 0
            if inside >= HOLD:
                stopped = k * dt
            cmd = 0.0 if abs(err) <= d_y else float(np.clip(P * err, -V_MAX, V_MAX))
        else:
            cmd = 0.0                                            # 멈춤 명령을 보냈지만 바퀴가 미끄러져 조금 더 감
        v += (cmd - v) * dt / TAU
        d -= v * dt
        log.append((round(k * dt, 3), round(float(y), 1), round(d, 4), round(v, 4)))
        if stopped is not None and abs(v) < 0.001:
            break
    return {"ok": stopped is not None and GRAB[0] <= d <= GRAB[1], "time": stopped, "final": d, "log": log}


# ---------------------------------------------------------------- 연습용 카메라 그림 (집기·놓기 앞에서 보이는 것)
SHAPES = {"cube": (50, 50), "box": (200, 40)}                    # 화면에서 큐브는 작은 네모, 상자는 넓은 네모
SPOTS = {"cube": (330, round(pixel_y(0.62))), "box": (500, 35)}   # 처음 보이는 가운데 (출발 거리 0.62 m)
RGB = {"red": (200, 30, 30), "green": (40, 160, 60), "blue": (30, 60, 190)}


def scene_image(items):
    """items: ["red cube"] 또는 ["red cube", "red box"] -> 640×480 RGB 그림, 물체마다 (이름, 상자)"""
    import cv2
    from color_lib import H, W
    img = np.zeros((H, W, 3), np.uint8)
    img[:] = np.linspace(120, 170, H).astype(np.uint8)[:, None, None]       # 회색 바닥
    boxes = []
    for i, name in enumerate(items):
        color, kind = name.split()
        (cx, cy), (w, h) = SPOTS[kind], SHAPES[kind]
        cx -= 160 * i if kind == "cube" and i else 0                         # 같은 종류가 또 있으면 옆으로
        x1, y1 = cx - w // 2, cy - h // 2
        cv2.rectangle(img, (x1, y1), (x1 + w, y1 + h), RGB[color], -1)
        boxes.append((name, (x1, y1, x1 + w, y1 + h)))
    return img, boxes
