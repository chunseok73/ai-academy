# 46권 · 10 실습 50 "Invalid sample rate": 16000 Hz 소리를 48000 Hz만 되는 스피커로 (수업 11/26 질문)
import matplotlib.pyplot as plt
import numpy as np

from sound_lib import OUT, read_wav, write_wav

data, rate = read_wav(OUT / "a440_3s.wav") if (OUT / "a440_3s.wav").exists() else (None, None)
if data is None:
    from sound_lib import room, tone
    write_wav(OUT / "a440_3s.wav", tone(440, 3.0) + room(3.0, np.random.default_rng(1)))
    data, rate = read_wav(OUT / "a440_3s.wav")
NEW = 48000


def resample(x, old, new):
    """값 사이를 직선으로 이어 새 시각의 값을 구함 (간단한 방법. 실제로는 scipy.signal.resample_poly 등)"""
    t_old = np.arange(len(x)) / old
    t_new = np.arange(round(len(x) * new / old)) / new
    return np.interp(t_new, t_old, x.astype(np.float64))


def peak_freq(x, r):
    """가장 센 주파수 (FFT)"""
    spec = np.abs(np.fft.rfft(x * np.hanning(len(x))))
    return np.fft.rfftfreq(len(x), 1 / r)[spec.argmax()]


good = resample(data, rate, NEW)
write_wav(OUT / "a440_48k.wav", good / 32768, NEW)
d2, r2 = read_wav(OUT / "a440_48k.wav")
write_wav(OUT / "a440_wrong.wav", data / 32768, NEW)        # 잘못된 방법: 값은 그대로, 머리에 48000만 적음
d3, r3 = read_wav(OUT / "a440_wrong.wav")
for name, d, r in (("원래 16000 Hz", data, rate), ("바꾼 48000 Hz", d2, r2), ("머리만 48000", d3, r3)):
    print(f"{name:12s}: 값 {len(d):6d}개 / {r}번 = {len(d) / r:.2f}초, 가장 센 주파수 {peak_freq(d, r):.0f} Hz")

plt.rcParams["font.family"] = "Malgun Gothic"
plt.rcParams["axes.unicode_minus"] = False
fig, ax = plt.subplots(figsize=(9, 3.2))
for d, r, style, label in ((data, rate, "o", "16000 Hz (값 사이 0.0625 ms)"), (d2, r2, ".", "48000 Hz로 바꿈 (값이 3배)")):
    n = int(r * 0.003)
    ax.plot(np.arange(n) / r * 1000, d[:n], style + "-", ms=4, lw=0.6, label=label)
ax.set_xlabel("시간(ms)")
ax.set_title("같은 3 ms를 16000 Hz와 48000 Hz로 나타냄", fontsize=10)
ax.grid(alpha=0.3)
ax.legend(fontsize=8)
fig.tight_layout()
plt.show()
