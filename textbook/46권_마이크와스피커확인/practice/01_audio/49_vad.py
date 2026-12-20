# 46권 · 10 실습 49 말이 끝난 것을 어떻게 알까 (VAD): threshold와 무음 시간을 바꿔 보기
import matplotlib.pyplot as plt
import numpy as np

from course_vad import record_vad
from sound_lib import OUT, make_talk, read_wav, write_wav

data, rate = read_wav(make_talk())
TRIES = [(0.003, 1.0, "수업 기본값"), (0.02, 1.0, "높은 threshold"), (0.003, 1.5, "무음 1.5초")]
MIN_DURATION = 0.5                                          # 수업: 이보다 짧으면 무시
results = []
for th, sil, note in TRIES:
    r = record_vad(data, rate, threshold=th, silence_duration=sil)
    results.append(r)
    if r is None:
        print(f"{note:12s} threshold {th}, 무음 {sil}초 -> 말을 못 찾음 ('no speech detected')")
        continue
    a, b = r
    kept = data[a * rate // 10:b * rate // 10]
    name = f"vad_{th}_{sil}.wav"
    write_wav(OUT / name, kept / 32768)
    short = " -> 너무 짧아 무시" if (b - a) / 10 < MIN_DURATION else ""
    print(f"{note:12s} threshold {th}, 무음 {sil}초 -> {a / 10:.1f}초에 시작, {b / 10:.1f}초에 끝, "
          f"녹음 {(b - a) / 10:.1f}초 ({name}){short}")

plt.rcParams["font.family"] = "Malgun Gothic"
plt.rcParams["axes.unicode_minus"] = False
fig, axes = plt.subplots(len(TRIES), 1, figsize=(10, 5.6), sharex=True)
t = np.arange(len(data)) / rate
for ax, (th, sil, note), r in zip(axes, TRIES, results):
    ax.plot(t, data / 32768, lw=0.4, color="#1F4E79")
    if r:
        ax.axvspan(r[0] / 10, r[1] / 10, color="orange", alpha=0.3, label="녹음되는 구간")
        ax.legend(loc="upper right", fontsize=8)
    ax.set_title(f"{note}: threshold {th}, 무음 {sil}초", fontsize=9)
    ax.set_ylim(-0.25, 0.25)
    ax.grid(alpha=0.3)
axes[-1].set_xlabel("시간(초)")
fig.tight_layout()
plt.show()
