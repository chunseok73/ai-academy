# 52권 · (49권과 같음) 48권과 같은 지도 읽기 도우미: 지도 파일(pgm + yaml)을 numpy 배열로 (ROS 없이도 씀, 45권 map_tools를 고침)
# 고친 점: pgm 머리의 # 설명 줄을 건너뜀, 빈 곳·벽·모름 세 가지로 나눔
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
WORLD_YAML = HERE / "world" / "arena.yaml"      # 연습용 로봇이 사는 '진짜 경기장' (수업 11/30 지도)


def read_yaml(yaml_path):
    """지도 yaml의 '이름: 값' 줄을 사전으로 (지도 yaml은 간단해서 직접 읽음)"""
    info = {}
    for line in Path(yaml_path).read_text(encoding="utf-8").splitlines():
        if ":" in line and not line.lstrip().startswith("#"):
            key, value = line.split(":", 1)
            info[key.strip()] = value.strip()
    info["origin"] = [float(v) for v in info["origin"].strip("[]").split(",")]
    for k in ("resolution", "occupied_thresh", "free_thresh"):
        info[k] = float(info[k])
    info["negate"] = int(info.get("negate", 0))
    return info


def read_pgm(pgm_path):
    """P5 pgm -> (2차원 배열, 머리 바이트). 머리: P5, (# 설명 줄), 가로 세로, 최댓값"""
    raw = Path(pgm_path).read_bytes()
    parts, pos = [], 0
    while len(parts) < 4:
        end = raw.index(b"\n", pos)
        line = raw[pos:end]
        pos = end + 1
        if line.startswith(b"#"):
            continue
        parts.extend(line.split())
    w, h = int(parts[1]), int(parts[2])
    return np.frombuffer(raw[pos:pos + w * h], np.uint8).reshape(h, w), raw[:pos]


def load_map(yaml_path=WORLD_YAML):
    """돌려줌: 그림 배열, 칸 상태(0 빈 곳, 100 벽, -1 모름), yaml 정보"""
    info = read_yaml(yaml_path)
    img, _ = read_pgm(Path(yaml_path).parent / info["image"])
    p = img / 255.0 if info["negate"] else (255 - img) / 255.0   # 어두울수록 벽일 확률(p)이 높음
    # nav2 map_server와 같은 규칙(trinary). 회색 205는 p = 0.196이라 free_thresh 0.25보다 작아 '빈 곳'이 됨 (10 실습 65)
    state = np.full(img.shape, -1, np.int8)
    state[p > info["occupied_thresh"]] = 100
    state[p < info["free_thresh"]] = 0
    return img, state, info


def extent(img, info):
    """matplotlib imshow에 줄 지도 범위 [왼, 오른, 아래, 위] (m)"""
    h, w = img.shape
    ox, oy, res = info["origin"][0], info["origin"][1], info["resolution"]
    return [ox, ox + w * res, oy, oy + h * res]


if __name__ == "__main__":
    img, state, info = load_map()
    print(f"지도 {img.shape[1]}×{img.shape[0]}칸, 칸 하나 {info['resolution']} m, 벽 칸 {(state == 100).sum()}개")
