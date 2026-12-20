# 46권 · 소리 도우미: 시험용 소리 만들기, WAV 쓰기와 읽기, 0.1초마다의 소리 크기
# 마이크 없이 공부하려고, 말소리 비슷한 소리를 숫자로 만듦 (사람 목소리가 아님)
import wave
from pathlib import Path

import numpy as np

RATE = 16000                 # 1초에 16000번 잼 (수업 arecord -r 16000, Whisper 권장)
HERE = Path(__file__).resolve().parent
OUT = HERE / "_out"


def tone(freq, sec, amp=0.3, rate=RATE):
    """freq Hz 사인파 (부저, 시험음)"""
    t = np.arange(int(sec * rate)) / rate
    return amp * np.sin(2 * np.pi * freq * t)


def room(sec, rng, noise=0.0008, rate=RATE):
    """조용한 방의 잡음"""
    return rng.normal(0, noise, int(sec * rate))


def speechlike(sec, amp, rng, rate=RATE):
    """말소리 비슷한 소리: 높이가 조금씩 변하는 140 Hz 근처의 배음 + 1초에 4번 커졌다 작아짐(음절)"""
    t = np.arange(int(sec * rate)) / rate
    f0 = 140 + 20 * np.sin(2 * np.pi * 0.7 * t)
    phase = 2 * np.pi * np.cumsum(f0) / rate
    voice = sum(np.sin(k * phase) / k for k in range(1, 8))
    env = 0.7 + 0.3 * np.sin(2 * np.pi * 4 * t)
    return amp * env * voice + room(sec, rng, rate=rate)


def to_int16(x):
    """-1.0~1.0 실수 -> S16_LE 정수 (-32768~32767)"""
    return np.clip(np.round(np.asarray(x) * 32767), -32768, 32767).astype("<i2")


def write_wav(path, x, rate=RATE):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with wave.open(str(path), "wb") as w:
        w.setnchannels(1)            # 모노 (수업 channels=1)
        w.setsampwidth(2)            # 2바이트 = 16비트 (수업 -f S16_LE, dtype int16)
        w.setframerate(rate)
        w.writeframes(to_int16(x).tobytes())
    return path


def read_wav(path):
    """돌려줌: int16 배열, 1초에 잰 횟수"""
    with wave.open(str(path), "rb") as w:
        assert w.getnchannels() == 1 and w.getsampwidth() == 2, "모노 16비트 WAV만"
        rate = w.getframerate()
        data = np.frombuffer(w.readframes(w.getnframes()), "<i2")
    return data, rate


def block_levels(data, rate, block_sec=0.1):
    """block_sec초마다의 소리 크기 = |값| / 32768 의 평균 (수업 soo_asr.py의 level 식)"""
    n = int(rate * block_sec)
    m = len(data) // n
    return np.abs(data[: m * n].reshape(m, n).astype(np.float32) / 32768.0).mean(axis=1)


TALK = [("방 잡음", 1.5, 0.0), ("작은 목소리", 1.5, 0.012), ("방 잡음", 1.2, 0.0),
        ("큰 목소리", 1.8, 0.12), ("방 잡음", 2.0, 0.0)]


def make_talk(path=OUT / "talk_test.wav", parts=TALK, seed=7):
    """parts 순서대로 이어 붙인 시험 녹음을 만듦"""
    rng = np.random.default_rng(seed)
    x = np.concatenate([speechlike(sec, amp, rng) if amp else room(sec, rng) for _, sec, amp in parts])
    return write_wav(path, x)
