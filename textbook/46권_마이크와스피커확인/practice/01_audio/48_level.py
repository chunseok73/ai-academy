# 46권 · 10 실습 48 소리 크기 재기: 수업 11/25 soo_asr.py --level(check_level)을 시험 녹음으로
import matplotlib.pyplot as plt
import numpy as np

from sound_lib import OUT, TALK, block_levels, make_talk, read_wav

path = make_talk()
data, rate = read_wav(path)
levels = block_levels(data, rate)
print(f"시험 녹음 {len(data) / rate:.1f}초: " + " -> ".join(f"{name} {sec}초" for name, sec, _ in TALK))
print("=== 볼륨 측정 (0.1초마다, 수업 check_level과 같은 모양) ===")
for i in range(0, len(levels), 10):
    print(f"{i / 10:4.1f}초  " + " ".join(f"{v:.4f}" for v in levels[i:i + 10]))
print("---------------------------------------")
print(f"최대: {levels.max():.4f}   최소: {levels.min():.4f}   평균: {levels.mean():.4f}")
print(f"권장 threshold: {(levels.max() + levels.min()) / 4:.4f}  (수업 식: (최대 + 최소) / 4)")
start = 0.0
for name, sec, _ in TALK:
    part = levels[round(start * 10):round((start + sec) * 10)]
    peak = np.abs(data[round(start * rate):round((start + sec) * rate)]).max() / 32767
    print(f"{name:6s} 평균 크기 {part.mean():.4f} ({20 * np.log10(part.mean()):6.1f} dB), 가장 큰 값 {peak:.0%}")
    start += sec

plt.rcParams["font.family"] = "Malgun Gothic"
plt.rcParams["axes.unicode_minus"] = False
fig, (a1, a2) = plt.subplots(2, 1, figsize=(10, 5.2), sharex=True)
a1.plot(np.arange(len(data)) / rate, data / 32768, lw=0.4, color="#1F4E79")
a1.set_ylabel("값 / 32768")
a1.set_title("시험 녹음의 모양과 0.1초마다의 크기", fontsize=10)
t = np.arange(len(levels)) / 10
a2.bar(t, levels, width=0.09, align="edge", color="#7FA7C9")
a2.axhline(0.003, color="green", ls="--", label="threshold 0.003 (수업 실측값)")
a2.axhline(0.02, color="crimson", ls=":", label="0.02 (수업: 이 마이크에 너무 높음)")
a2.set_yscale("log")
a2.minorticks_off()
a2.set_yticks([0.001, 0.003, 0.01, 0.02, 0.1])
a2.set_yticklabels(["0.001", "0.003", "0.01", "0.02", "0.1"])                # 눈금을 소수로 (10의 거듭제곱 표기 대신)
a2.set_xlabel("시간(초)")
a2.set_ylabel("크기 (로그 눈금)")
a2.legend(loc="upper left", fontsize=8)
for ax in (a1, a2):
    ax.grid(alpha=0.3)
fig.tight_layout()
plt.show()
