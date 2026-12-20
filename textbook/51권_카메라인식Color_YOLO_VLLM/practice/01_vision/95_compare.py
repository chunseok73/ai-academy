# 51권 · 10 실습 95 세 가지 방법 비교: 같은 그림에서 "빨간 큐브"와 "초록 큐브"를 Color, YOLO, VLLM으로 찾기
#   찾은 가운데 점과 집기 기준점(320, 240)의 차이 × P(0.0008, 수업 12/03)를 함께 봄
import time

from color_lib import color_detect, make_scene
from vision_lib import VLM_SIZE, ask_vlm, find_box, to_pixel, yolo_detect

PICK, P = (320, 240), 0.0008
rgb = make_scene(red_x=200)                                     # 빨간 큐브가 왼쪽에 있는 그림
H, W = rgb.shape[:2]


def line(method, target, center, sec, note=""):
    if center is None:
        print(f"{method:5s} {target:8s} 못 찾음{'':31s} {sec * 1000:9.0f}ms  {note}")
        return
    dx, dy = center[0] - PICK[0], center[1] - PICK[1]
    print(f"{method:5s} {target:8s} 가운데 ({center[0]:3d}, {center[1]:3d}) 차이 ({dx:+4d}, {dy:+4d}) "
          f"× P = ({dx * P:+.3f}, {dy * P:+.3f}) {sec * 1000:9.0f}ms  {note}")


print("방법  찾을 것   결과" + " " * 55 + "걸린 시간")
for target, color in [("red cube", "red"), ("green cube", "green")]:
    t0 = time.perf_counter()
    found = color_detect(rgb, [{"color_name": color, "detect_type": "rect"}])
    line("Color", target, (found[0]["x"], found[0]["y"]) if found else None, time.perf_counter() - t0, f"색 범위 {color!r}")

    found, sec = yolo_detect(rgb, "yolo26n", conf=0.5)
    line("YOLO", target, None, sec, f"찾은 것 {[f['name'] for f in found]} (80가지에 큐브가 없음)")

    text, sec, sent = ask_vlm(rgb, f'Find the {target}. Answer only JSON: {{"bbox_2d": [x1, y1, x2, y2]}}', size=VLM_SIZE)
    box = find_box(text)
    if box:
        b = to_pixel(box, W, H, sent)
        line("VLLM", target, ((b[0] + b[2]) // 2, (b[1] + b[3]) // 2), sec, f"말로 지정, 상자 {b}")
    else:
        line("VLLM", target, None, sec, "대답: " + text[:40])
