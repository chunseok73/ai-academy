# 50권 · 10 실습 81 들을 때: 말이 끝나면 멈추고(VAD), 그 부분만 글로 (수업 11/25 SooASR.asr()의 1) 녹음 2) 저장 3) 전송)
import numpy as np

from voice_lib import OUT, RATE, asr, listen, make_mic, tts, write_wav

speech = tts("앞으로 1미터 가서 뒤돌아", OUT / "mic_speech.wav")
rng = np.random.default_rng(3)
t = np.arange(int(1.5 * RATE)) / RATE
hum = 0.05 * np.sin(2 * np.pi * 220 * t) * (0.6 + 0.4 * np.sin(2 * np.pi * 3 * t))   # 말이 아닌 소리(웅웅)
CASES = [("조용한 방", make_mic(None, before=2.0, after=2.0)),
         ("말 한 문장", make_mic(speech)),
         ("말 아닌 소리", np.concatenate([make_mic(None, 1.0, 0.0), hum.astype(np.float32) + rng.normal(0, 0.0008, len(t)).astype(np.float32),
                                         make_mic(None, 0.0, 1.5)]))]
for name, x in CASES:
    write_wav(OUT / f"mic_{name}.wav", x)
    audio = listen(x)                                  # 수업 record_vad: 말 시작 뒤 조용한 1초면 끝
    if audio is None:
        print(f"[{name}] {len(x) / RATE:.1f}초 들음 -> 말 없음 (수업: no speech detected, ASR로 보내지 않음)")
        continue
    text, sec = asr(audio)
    print(f"[{name}] {len(x) / RATE:.1f}초 중 앞 {len(audio) / RATE:.1f}초를 ASR로 -> {text!r} ({sec:.1f}초)")
