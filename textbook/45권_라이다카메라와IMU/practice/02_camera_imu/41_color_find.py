# 45권 · 10 실습 41 색 범위로 물체 찾기, 결과를 그림으로
import matplotlib.pyplot as plt

from ros_lib import HERE, show

show(["python3 color_find.py"], bg=["python3 fake_camera.py"])

plt.rcParams["font.family"] = "Malgun Gothic"
fig, axes = plt.subplots(1, 3, figsize=(11, 3.0))
for ax, (file, title) in zip(axes, [("frame.png", "받은 영상 (+ = 기준점 320, 240)"),
                                     ("mask0.png", "원래 값 (a≥135, b≤255)의 흰 곳"),
                                     ("mask1.png", "고친 값 (a≥165, b≤190)의 흰 곳")]):
    img = plt.imread(HERE / "_out" / file)
    ax.imshow(img, cmap="gray" if img.ndim == 2 else None)
    ax.plot(320, 240, "+", color="lime", ms=12)
    ax.set_title(title, fontsize=10)
    ax.set_xticks([])
    ax.set_yticks([])
fig.tight_layout()
plt.show()
