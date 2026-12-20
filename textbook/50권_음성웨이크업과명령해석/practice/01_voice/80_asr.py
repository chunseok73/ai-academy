# 50권 · 10 실습 80 말을 글로 (ASR). 수업 11/25 soo_asr.py는 녹음을 OpenAI Whisper(whisper-1)로 보냈고, 여기서는 같은 Whisper를 이 PC에서
from voice_lib import OUT, asr, cer, tts_many

SENTENCES = ["앞으로 2초 가", "왼쪽으로 90도 돌아", "빨간 큐브를 빨간 상자에 넣어",
             "한 변이 50센티인 사각형을 그려", "파란 큐브를 파란 상자에 넣어줘", "오늘 기분 어때?"]
HINT = "로봇 명령: 앞으로, 뒤로, 왼쪽, 오른쪽, 2초, 90도, 빨간 큐브, 파란 상자"
files = tts_many([(s, OUT / f"say_{i}.wav") for i, s in enumerate(SENTENCES)])

for name, size, prompt in [("tiny", "tiny", None), ("small", "small", None), ("small+힌트", "small", HINT)]:
    print(f"== {name}")
    total_cer, total_sec = 0.0, 0.0
    for s, f in zip(SENTENCES, files):
        text, sec = asr(f, size=size, prompt=prompt)
        e = cer(s, text)
        total_cer, total_sec = total_cer + e, total_sec + sec
        print(f"  {s:20} -> {text:24} 오류율 {e:.2f}  {sec:.1f}초")
    print(f"  평균 오류율 {total_cer / len(SENTENCES):.2f}, 한 문장 평균 {total_sec / len(SENTENCES):.1f}초")
