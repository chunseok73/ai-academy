# 45권 · 10 실습 40 컬러 영상과 깊이 영상 보기
import matplotlib.pyplot as plt
import numpy as np

from ros_lib import HERE, show

show(["python3 grab_image.py"], bg=["python3 fake_camera.py"])

plt.rcParams["font.family"] = "Malgun Gothic"
rgb = plt.imread(HERE / "_out" / "rgb.png")
depth = np.load(HERE / "_out" / "depth.npy").astype(float)
depth[depth == 0] = np.nan                                    # 못 잰 곳(0)은 그리지 않음
fig, (a1, a2) = plt.subplots(1, 2, figsize=(10.5, 3.9))
a1.imshow(rgb)
a1.plot(320, 240, "+", color="white", ms=14)
a1.set_title("rgb0/image (x는 오른쪽, y는 아래로 늘어남)", fontsize=10)
im = a2.imshow(depth, cmap="viridis_r")
a2.set_title("depth0/image_raw (mm, 흰 곳은 0 = 못 잼)", fontsize=10)
fig.colorbar(im, ax=a2, fraction=0.035)
fig.tight_layout()
plt.show()
