# 50권 · 10 실습 79 글을 말로 (TTS). 수업 11/25 soo_open_tts.py의 tts.save_audio처럼 WAV 파일로 저장 (소리는 내지 않음)
import matplotlib.pyplot as plt
import numpy as np

from voice_lib import OUT, RATE, levels, read_wav, tts_many

SAY = "빨간 큐브를 빨간 상자에 넣어"
files = tts_many([(SAY, OUT / f"tts_rate{r:+d}.wav", r) for r in (-3, 0, 3)])   # 빠르기만 바꿔 세 번
for f in files:
    x, rate = read_wav(f)
    print(f"{f.name:18} {rate} Hz, {len(x)}개, {len(x) / rate:.2f}초, 파일 {f.stat().st_size}바이트")

x, rate = read_wav(OUT / "tts_rate+0.wav")
lv = levels(x)
print("0.1초마다 소리 크기(앞 12개):", [round(float(v), 4) for v in lv[:12]])
print(f"말소리 블록(크기 > 0.003): {int((lv > 0.003).sum())}개 / {len(lv)}개")

plt.rcParams["font.family"] = "Malgun Gothic"
plt.rcParams["axes.unicode_minus"] = False
fig, (a1, a2) = plt.subplots(2, 1, figsize=(7.5, 4.6), sharex=True)
t = np.arange(len(x)) / RATE
a1.plot(t, x, color="#1F4E79", lw=0.4)
a1.set_ylabel("값 (-1~1)")
a1.set_title(f"TTS로 만든 '{SAY}'", fontsize=10)
a2.bar(np.arange(len(lv)) * 0.1 + 0.05, lv, width=0.09, color=["#C0504D" if v > 0.003 else "#A6A6A6" for v in lv])
a2.axhline(0.003, color="k", ls="--", lw=0.8, label="수업 threshold 0.003")
a2.set_yscale("log")
a2.set_ylim(1e-5, 0.5)
a2.set_xlabel("시간 (초)")
a2.set_ylabel("0.1초 크기")
a2.legend(fontsize=8, loc="upper right")
fig.tight_layout()
plt.show()
