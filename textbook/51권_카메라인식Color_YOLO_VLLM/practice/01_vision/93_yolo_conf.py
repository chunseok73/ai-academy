# 51권 · 10 실습 93 확실한 정도(conf)와 모델 크기: 수업 12/07 yolo_detect.launch.py conf:=0.5, 26n과 v11n 빠르기
import time
from collections import Counter
from pathlib import Path

import ultralytics

from color_lib import make_scene
from vision_lib import load_rgb, yolo_detect

bus = load_rgb(Path(ultralytics.__file__).parent / "assets" / "bus.jpg")
for model in ["yolo26n", "yolo11n"]:
    yolo_detect(bus, model)                                       # 처음 한 번은 준비가 길어서 빼고 잼
    print(f"--- {model}")
    for conf in (0.1, 0.25, 0.5, 0.8):
        found, sec = yolo_detect(bus, model, conf=conf)
        names = Counter(f["name"] for f in found)
        low = min((f["conf"] for f in found), default=None)
        print(f"  conf {conf:<4}: {len(found):2d}개 {dict(names)}  가장 낮은 확실한 정도 {low}")
    scene = make_scene()
    t0 = time.perf_counter()
    for i in range(10):
        yolo_detect(scene, model)
    sec = (time.perf_counter() - t0) / 10
    print(f"  640×480 한 장에 {sec * 1000:.0f}ms -> 1초에 약 {1 / sec:.1f}장")
