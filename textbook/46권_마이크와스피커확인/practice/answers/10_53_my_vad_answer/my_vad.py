# 46권 · 10 실습 53 해답: 긴 녹음에서 말한 구간 모두 찾기
import sys
import wave

import numpy as np

THRESHOLD = 0.003     # 이보다 크면 소리 블록
GAP = 5               # 조용한 블록이 5개(0.5초) 이어지면 구간 끝
MIN_LEN = 0.3         # 이보다 짧은 구간은 버림 (초)

with wave.open(sys.argv[1], "rb") as w:
    rate = w.getframerate()
    data = np.frombuffer(w.readframes(w.getnframes()), "<i2")
n = rate // 10
levels = [np.abs(data[i * n:(i + 1) * n].astype(np.float32) / 32768).mean() for i in range(len(data) // n)]

segments = []
start = last = None
for i, lv in enumerate(levels):
    if lv > THRESHOLD:
        if start is None:
            start = i
        last = i
    elif start is not None and i - last >= GAP:
        segments.append((start, last + 1))
        start = None
if start is not None:
    segments.append((start, last + 1))

segments = [(a / 10, b / 10) for a, b in segments if (b - a) / 10 >= MIN_LEN]
for k, (a, b) in enumerate(segments, 1):
    print(f"구간 {k}: {a:.1f}~{b:.1f}초")
if not segments:
    print("구간 없음")
