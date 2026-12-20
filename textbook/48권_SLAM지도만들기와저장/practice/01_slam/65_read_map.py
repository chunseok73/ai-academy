# 48권 · 10 실습 65 지도 파일 읽기: pgm은 숫자 그림, yaml은 그 그림의 설명
import matplotlib.pyplot as plt
import numpy as np

from map_tools import HERE, extent, load_map, read_pgm
from ros_lib import show

# 1) ROS 2의 map_server로 수업 1팀 지도를 열어 /map 칸 값을 세기 (Nav2가 지도를 여는 방법)
(HERE / "_out").mkdir(exist_ok=True)
(HERE / "_out" / "team1_free019.yaml").write_text(
    (HERE / "course" / "team1_map.yaml").read_text(encoding="utf-8")
    .replace("image: team1_map.pgm", "image: ../course/team1_map.pgm").replace("free_thresh: 0.25", "free_thresh: 0.19"),
    encoding="utf-8")
for yaml_name in ("course/team1_map.yaml", "_out/team1_free019.yaml"):
    show(["grep -E 'image|thresh' " + yaml_name,
          "ros2 lifecycle set /map_server configure && ros2 lifecycle set /map_server activate",
          "python3 map_count.py"],
         bg=[f"ros2 run nav2_map_server map_server --ros-args -p yaml_filename:={yaml_name}"])

# 2) 파일을 직접 읽기 (Windows 파이썬)
MAPS = [("저장한 지도 map_study", HERE / "saved_maps" / "map_study.yaml"),
        ("수업 1팀 지도", HERE / "course" / "team1_map.yaml"),
        ("수업 손질한 지도", HERE / "course" / "edited_map.yaml")]
NAMES = {0: "벽(검정)", 205: "모름(회색)", 254: "빈 곳(흰색)"}

plt.rcParams["font.family"] = "Malgun Gothic"
plt.rcParams["axes.unicode_minus"] = False
fig, axes = plt.subplots(1, 3, figsize=(12, 4.4))
for ax, (title, yaml_path) in zip(axes, MAPS):
    img, state, info = load_map(yaml_path)
    _, head = read_pgm(yaml_path.parent / info["image"])
    h, w = img.shape
    print(f"[{title}] {info['image']}  머리 {head!r}")
    print(f"  {w}×{h}칸 × {info['resolution']} m = {w * info['resolution']:.2f}×{h * info['resolution']:.2f} m, "
          f"왼쪽 아래 모서리(origin) ({info['origin'][0]}, {info['origin'][1]})")
    values, counts = np.unique(img, return_counts=True)
    print("  " + ", ".join(f"{v} {NAMES.get(int(v), '?')} {c}칸" for v, c in zip(values, counts)))
    ax.imshow(img, cmap="gray", extent=extent(img, info), vmin=0, vmax=255)
    ax.plot(0, 0, "r+", ms=12, mew=2)
    ax.set_title(f"{title}\n{w}×{h}칸", fontsize=9)
    ax.set_xlabel("x (m)")
    ax.grid(alpha=0.25)
axes[0].set_ylabel("y (m)")
fig.tight_layout()
plt.show()
