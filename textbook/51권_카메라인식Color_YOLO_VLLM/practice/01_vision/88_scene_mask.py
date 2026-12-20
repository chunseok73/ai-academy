# 51권 · 10 실습 88 색 범위로 물체 찾기: 연습용 카메라 그림과 색마다의 마스크(범위 안 흰색)
import matplotlib.pyplot as plt

from color_lib import LAB_RANGES, color_mask, make_scene

rgb = make_scene()
print("그림 크기", rgb.shape, "자료형", rgb.dtype)
for color in LAB_RANGES:
    m = color_mask(rgb, color)
    print(f"{color:6s} 범위 (L, a, b) {LAB_RANGES[color][0]} ~ {LAB_RANGES[color][1]}: 흰 픽셀 {int((m > 0).sum()):6d}개")

plt.rcParams["font.family"] = "Malgun Gothic"
fig, axes = plt.subplots(1, 5, figsize=(13, 2.6))
axes[0].imshow(rgb)
axes[0].set_title("연습용 카메라 640×480", fontsize=10)
for ax, color in zip(axes[1:], LAB_RANGES):
    ax.imshow(color_mask(rgb, color), cmap="gray")
    ax.set_title(f"{color} 범위 안", fontsize=10)
for ax in axes:
    ax.set_xticks([])
    ax.set_yticks([])
fig.tight_layout()
plt.show()
