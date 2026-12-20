# 46권 · 10 실습 47 소리는 숫자: 부저 소리와 시험음을 WAV로 만들고, 크기와 바이트 보기
import wave

import matplotlib.pyplot as plt
import numpy as np

from sound_lib import OUT, RATE, read_wav, room, tone, write_wav


def beep(freq, on_time, off_time, repeat, amp=0.3):
    """수업 11/24 부저 명령 {freq, on_time, off_time, repeat}을 소리로"""
    one = np.concatenate([tone(freq, on_time, amp), np.zeros(int(off_time * RATE))])
    return np.tile(one, repeat)


files = {
    "beep_once.wav": beep(1900, 0.2, 0.01, 1),           # "삐-" 한 번
    "beep_three.wav": beep(1900, 0.1, 0.1, 3),           # "삐삐삐" 세 번
    "a440_3s.wav": tone(440, 3.0) + room(3.0, np.random.default_rng(1)),   # 3초 시험음 (수업 arecord -d 3)
}
for name, x in files.items():
    write_wav(OUT / name, x)

path = OUT / "a440_3s.wav"
with wave.open(str(path), "rb") as w:
    print(f"{path.name}: 채널 {w.getnchannels()}, 한 값 {w.getsampwidth()}바이트, 1초에 {w.getframerate()}번, "
          f"값 {w.getnframes()}개 = {w.getnframes() / w.getframerate():.1f}초")
size = path.stat().st_size
print(f"파일 크기 {size}바이트 = 머리(헤더) 44 + 3초 × 16000번 × 2바이트 {3 * 16000 * 2}")
print(f"1분 녹음이면 {60 * 16000 * 2 / 1e6:.2f} MB, 48000 Hz 스테레오면 {60 * 48000 * 2 * 2 / 1e6:.2f} MB")
data, rate = read_wav(path)
print("처음 값 8개:", data[:8].tolist())
raw = path.read_bytes()[44:52]
print("그 바이트:", raw.hex(" "), " <- 작은 자리 바이트가 먼저 (LE = little endian)")
v = int(data[1])
print(f"두 번째 값 {v} = 0x{v & 0xFFFF:04x} -> 파일에는 {raw[2]:02x} {raw[3]:02x} 순서")
for name in ("beep_once.wav", "beep_three.wav"):
    d, r = read_wav(OUT / name)
    print(f"{name}: {len(d) / r:.2f}초, 가장 큰 값 {np.abs(d).max()} (최대 32767의 {np.abs(d).max() / 32767:.0%})")

plt.rcParams["font.family"] = "Malgun Gothic"
plt.rcParams["axes.unicode_minus"] = False
fig, axes = plt.subplots(1, 3, figsize=(11.5, 3.2))
for ax, name, title in ((axes[0], "beep_once.wav", "부저 '삐-' (1900 Hz, 0.2초)"), (axes[1], "beep_three.wav", "부저 '삐삐삐' (0.1초씩 3번)")):
    d, r = read_wav(OUT / name)
    ax.plot(np.arange(len(d)) / r, d, lw=0.5, color="#1F4E79")
    ax.set_title(title, fontsize=10)
    ax.set_xlabel("시간(초)")
n = 80
axes[2].plot(np.arange(n) / rate * 1000, data[:n], "o-", ms=3, lw=0.8, color="crimson")
axes[2].set_title("440 Hz 시험음의 처음 5 ms (점 하나 = 값 하나)", fontsize=10)
axes[2].set_xlabel("시간(ms)")
for ax in axes:
    ax.grid(alpha=0.3)
axes[0].set_ylabel("값 (S16_LE)")
fig.tight_layout()
plt.show()
