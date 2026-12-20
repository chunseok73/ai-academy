# 51권 · 10 실습 92 YOLO로 물체 찾기: 공부한 80가지 물건이면 이름·상자·확실한 정도를 알려 줌 (수업 12/07 yolo_node)
from pathlib import Path

import matplotlib.pyplot as plt
import ultralytics
from matplotlib.patches import Rectangle

from color_lib import make_scene
from vision_lib import load_rgb, load_yolo, yolo_detect

names = load_yolo("yolo26n").names                               # 번호 -> 물건 이름 (COCO 80가지)
print("아는 물건", len(names), "가지:", ", ".join(list(names.values())[:12]), "...")
for word in ["cup", "sports ball", "cube", "box", "robot"]:
    print(f"  {word!r} 을 아나?", word in names.values())

bus = load_rgb(Path(ultralytics.__file__).parent / "assets" / "bus.jpg")   # ultralytics에 들어 있는 시험 사진
scene = make_scene()
plt.rcParams["font.family"] = "Malgun Gothic"
fig, axes = plt.subplots(1, 2, figsize=(10, 4.2), gridspec_kw={"width_ratios": [810 / 1080, 640 / 480]})
for ax, (title, img) in zip(axes, [("bus.jpg", bus), ("연습용 카메라", scene)]):
    found, sec = yolo_detect(img, "yolo26n", conf=0.5)
    print(f"--- {title} {img.shape[1]}×{img.shape[0]}: {len(found)}개, {sec:.2f}초")
    for f in found:
        print("  ", f)
        x1, y1, x2, y2 = f["box"]
        ax.add_patch(Rectangle((x1, y1), x2 - x1, y2 - y1, fill=False, color="yellow", lw=2))
        ax.text(x1, y1, f'{f["name"]} {f["conf"]}', color="black", backgroundcolor="yellow", fontsize=8)
    ax.imshow(img)
    ax.set_title(f"{title}: {len(found)}개 찾음", fontsize=10)
    ax.set_xticks([])
    ax.set_yticks([])
fig.tight_layout()
plt.show()
