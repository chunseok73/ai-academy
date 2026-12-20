# 50권 · 10 실습 82 한 파일로 만든 음성 비서 (수업 11/25 대화 프로그램, 11/26 soo_open_agent.py와 같은 순서)
# 깨우기(웨이크워드) -> 듣기(VAD) -> 글로(ASR) -> 명령 해석(LLM) -> 검사 -> 움직이기 -> 대답(TTS)
import time

from fake_serial import WAKE, FakeSerial, WakeListener
from prompts import MOVE_PROMPT
from voice_guard import plan
from voice_lib import OUT, RATE, asr, ask_llm, listen, make_mic, tts, tts_many

# 연습용 마이크: 깨울 때마다 들어올 말 (None은 아무 말도 안 함)
SAY = ["앞으로 1미터 가서 뒤돌아", None, "춤춰 봐"]
wavs = tts_many([(s, OUT / f"loop_say_{i}.wav") for i, s in enumerate(SAY) if s])
mics = iter([make_mic(wavs.pop(0) if s else None, seed=i) for i, s in enumerate(SAY)])
# 연습용 웨이크업 모듈: 잡음 바이트 사이에 "Hello, Hiwonder" 신호 세 번 (세 번째는 두 번에 나뉘어 옴)
ser = FakeSerial([b"\x00" * 8, WAKE, b"\x11" * 4, WAKE + b"\x22", b"", WAKE[:2], WAKE[2:]])
keyword = WakeListener(ser)

turn = 0
print("(0) 웨이크워드 기다리는 중 ...")
while ser.waiting():
    if not keyword.wakeup():                           # 수업: if keyword.wakeup():
        continue
    turn += 1
    print(f"--- {turn}번째: (1) 깨어남! (수업: wakeup.wav 재생)")
    audio = listen(next(mics))                         # (2) 듣기
    if audio is None:
        print("    (2) 말 없음 -> 다시 기다림 (수업: no_voice.wav 재생)")
        continue
    text, s1 = asr(audio)                              # (3) 글로
    print(f"    (2) {len(audio) / RATE:.1f}초 들음  (3) ASR: {text!r}  {s1:.1f}초")
    reply, s2 = ask_llm(MOVE_PROMPT, text)             # (4) 명령 해석
    print(f"    (4) LLM: {reply}  {s2:.1f}초")
    response, steps = plan(reply)                      # (5) 검사
    if response is None:
        response, steps = reply, []                    # JSON이 아니면 답 전체를 말함 (수업 else: response = result)
    moving = 0.0
    for call, result, value in steps:                  # (6) 움직이기: 진짜 로봇이면 t초 동안 움직이고, 그동안은 듣지 못함
        if result == "실행":
            moving += value[3]
            print(f"    (6) ▶ {call:16} [x, y, z, t] = {value}")
        else:
            print(f"    (6) ✕ {call:16} {value}")
    t0 = time.perf_counter()
    f = tts(response, OUT / f"loop_reply_{turn}.wav")  # (7) 대답 말하기 (파일로만)
    print(f"    (7) TTS: {response!r} -> {f.name} ({time.perf_counter() - t0:.1f}초), 움직이는 시간 {moving:.1f}초")
print("(끝) 웨이크업 모듈에서 더 온 것이 없음")
