# 45권 · 지도 읽기 도우미: 수업 지도(map_01.pgm + map_01.yaml)를 numpy 배열로 (ROS 없이도 씀)
from pathlib import Path

import numpy as np

MAP_YAML = Path(__file__).resolve().parent / "map" / "map_01.yaml"


def load_map(yaml_path=MAP_YAML):
    """돌려줌: 그림(0 검정=벽, 254 흰색=빈 곳, 205 회색=모름), 벽 여부(True/False), 칸 크기 m, 왼쪽 아래 x, y"""
    info = {}
    for line in Path(yaml_path).read_text(encoding="utf-8").splitlines():
        if ":" in line and not line.startswith("#"):
            key, value = line.split(":", 1)
            info[key.strip()] = value.strip()
    raw = (Path(yaml_path).parent / info["image"]).read_bytes()
    magic, size, maxval, data = raw.split(b"\n", 3)          # P5 형식: 머리 세 줄(P5, 가로 세로, 255) + 픽셀
    w, h = map(int, size.split())
    img = np.frombuffer(data, np.uint8).reshape(h, w)
    occupied = (255 - img) / 255.0 > float(info["occupied_thresh"])   # 어두울수록 벽일 확률이 높음
    ox, oy = (float(v) for v in info["origin"].strip("[]").split(",")[:2])
    return img, occupied, float(info["resolution"]), ox, oy


def extent(img, res, ox, oy):
    """matplotlib imshow에 줄 지도 범위 [왼, 오른, 아래, 위] (m)"""
    h, w = img.shape
    return [ox, ox + w * res, oy, oy + h * res]


if __name__ == "__main__":
    img, occ, res, ox, oy = load_map()
    print(f"지도 {img.shape[1]}×{img.shape[0]}칸, 칸 하나 {res} m, 벽 칸 {occ.sum()}개, 왼쪽 아래 ({ox}, {oy})")
