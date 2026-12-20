# 50권 · 음성 실습 도우미: 글 -> 말(TTS), 말 -> 글(ASR), 글 -> 명령(LLM)을 모두 이 PC 안에서
# 스피커로 소리를 내거나 마이크로 녹음하지 않습니다. TTS는 WAV 파일로 저장만 하고, ASR은 그 파일을 읽습니다.
#   TTS: Windows에 들어 있는 한국어 목소리(Microsoft Heami)   (수업: OpenAI tts-1, gpt-4o-mini-tts)
#   ASR: Whisper를 이 PC에서 돌리는 faster-whisper             (수업: OpenAI whisper-1, gpt-transcribe)
#   LLM: 이 PC의 Ollama qwen2.5                                (수업: OpenAI gpt-4o-mini)
import json
import os
import subprocess
import time
import wave
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
OUT = HERE / "_out"
RATE = 16000                                    # Whisper가 받는 소리: 1초에 16000번, 모노 (수업 SooASR rate=16000)
MODEL_DIR = Path(os.environ.get("STUDY_WHISPER_DIR", HERE / "whisper_models"))
OLLAMA = "http://localhost:11434/v1"
LLM_MODEL = "qwen2.5:7b-instruct-q4_K_M"

# ---------------------------------------------------------------- TTS: 글 -> WAV 파일
_PS = r"""
Add-Type -AssemblyName System.Speech
$jobs = $env:STUDY_TTS_JOBS | ConvertFrom-Json
$s = New-Object System.Speech.Synthesis.SpeechSynthesizer
$s.SelectVoice($env:STUDY_TTS_VOICE)
$fmt = New-Object System.Speech.AudioFormat.SpeechAudioFormatInfo(16000, [System.Speech.AudioFormat.AudioBitsPerSample]::Sixteen, [System.Speech.AudioFormat.AudioChannel]::Mono)
foreach ($j in $jobs) {
    $s.Rate = [int]$j.rate
    $s.SetOutputToWaveFile($j.path, $fmt)
    $s.Speak($j.text)
    $s.SetOutputToNull()
}
$s.Dispose()
"""


def tts_many(jobs, voice="Microsoft Heami Desktop"):
    """jobs: [(글, 저장할 WAV, 빠르기 -10~10)] -> WAV 파일들. 스피커로 내지 않고 파일로만 (수업 tts.save_audio)"""
    data = []
    for text, path, *rate in jobs:
        Path(path).parent.mkdir(parents=True, exist_ok=True)
        data.append({"text": text, "path": str(Path(path).resolve()), "rate": rate[0] if rate else 0})
    env = {**os.environ, "STUDY_TTS_JOBS": json.dumps(data, ensure_ascii=False), "STUDY_TTS_VOICE": voice}
    r = subprocess.run(["powershell", "-NoProfile", "-NonInteractive", "-Command", _PS], env=env,
                       capture_output=True, stdin=subprocess.DEVNULL)
    if r.returncode:
        raise RuntimeError("TTS 실패: " + r.stderr.decode("cp949", "replace")[-300:])
    return [Path(d["path"]) for d in data]


def tts(text, path, rate=0):
    return tts_many([(text, path, rate)])[0]


# ---------------------------------------------------------------- WAV 읽기·쓰기 (46권과 같음)
def read_wav(path):
    """돌려줌: -1~1 실수 배열(float32), 1초에 잰 횟수"""
    with wave.open(str(path), "rb") as w:
        assert w.getnchannels() == 1 and w.getsampwidth() == 2, "모노 16비트 WAV만"
        rate = w.getframerate()
        x = np.frombuffer(w.readframes(w.getnframes()), "<i2").astype(np.float32) / 32768
    return x, rate


def write_wav(path, x, rate=RATE):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with wave.open(str(path), "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(rate)
        w.writeframes(np.clip(np.round(np.asarray(x) * 32767), -32768, 32767).astype("<i2").tobytes())
    return path


def levels(x, rate=RATE, block_sec=0.1):
    """0.1초마다의 소리 크기 = |값|의 평균 (수업 soo_asr.py의 level 식)"""
    n = int(rate * block_sec)
    m = len(x) // n
    return np.abs(x[: m * n].reshape(m, n)).mean(axis=1)


# ---------------------------------------------------------------- 연습용 마이크
def make_mic(speech=None, before=1.0, after=1.5, noise=0.0008, seed=7):
    """방 잡음 before초 + 말(WAV 파일, 없으면 잡음만) + 잡음 after초 = 마이크로 들어온 소리 흉내"""
    rng = np.random.default_rng(seed)
    parts = [rng.normal(0, noise, int(before * RATE))]
    if speech is not None:
        x, _ = read_wav(speech)
        parts.append(x + rng.normal(0, noise, len(x)))
    parts.append(rng.normal(0, noise, int(after * RATE)))
    return np.concatenate(parts).astype(np.float32)


def listen(x, threshold=0.003, silence_duration=1.0, max_duration=15.0, min_duration=0.5):
    """수업 SooASR의 record_vad와 같은 판단을 마이크 대신 배열에서 (0.1초씩 읽음)
    말이 시작된 뒤 조용한 블록이 1초 이어지면 끝. 돌려줌: 처음부터 끝까지의 소리, 말이 없거나 짧으면 None"""
    block = int(RATE * 0.1)
    started, silent, end = False, 0, None
    for i in range(min(int(max_duration / 0.1), len(x) // block)):
        level = np.abs(x[i * block:(i + 1) * block]).mean()
        if level > threshold:
            started, silent = True, 0
        elif started:
            silent += 1
            if silent >= int(silence_duration / 0.1):
                end = i + 1
                break
    if not started:
        return None                                   # 수업: no speech detected
    audio = x[: (end or i + 1) * block]
    return audio if len(audio) >= RATE * min_duration else None


# ---------------------------------------------------------------- ASR: 말 -> 글
_models = {}


def load_asr(size="small"):
    """Whisper 모델(faster-whisper, CPU, int8)을 불러옴. 없으면 처음 한 번만 내려받음 (tiny 약 75 MB, small 약 460 MB)"""
    if size not in _models:
        folder = MODEL_DIR / f"faster-whisper-{size}"
        if not (folder / "model.bin").exists():
            os.environ.setdefault("HF_HUB_DISABLE_TELEMETRY", "1")
            from faster_whisper.utils import download_model
            print(f"(처음 한 번) Whisper {size} 모델 내려받는 중 ...")
            download_model(size, output_dir=str(folder))
        from faster_whisper import WhisperModel
        _models[size] = WhisperModel(str(folder), device="cpu", compute_type="int8")
    return _models[size]


def asr(x, size="small", prompt=None, language="ko"):
    """말 -> 글. x: 16 kHz 실수 배열 또는 WAV 파일. 돌려줌: (글, 걸린 초)
    파일 이름을 그대로 주면 faster-whisper가 av로 읽는데, 이 PC의 av 19와 맞지 않아(TypeError) 배열로 읽어서 줌"""
    if not isinstance(x, np.ndarray):
        x, rate = read_wav(x)
        assert rate == RATE, "16 kHz WAV만"
    model = load_asr(size)
    t0 = time.perf_counter()
    segs, _ = model.transcribe(x, language=language, beam_size=1, initial_prompt=prompt)
    text = "".join(s.text for s in segs).strip()
    return text, time.perf_counter() - t0


def cer(ref, hyp):
    """글자 오류율: 띄어쓰기·문장 부호를 빼고, 몇 글자를 고쳐야 같아지는지 ÷ 정답 글자 수"""
    keep = lambda s: [c for c in s if c.isalnum()]
    a, b = keep(ref), keep(hyp)
    d = list(range(len(b) + 1))
    for i, ca in enumerate(a, 1):
        prev, d[0] = d[0], i
        for j, cb in enumerate(b, 1):
            prev, d[j] = d[j], min(d[j] + 1, d[j - 1] + 1, prev + (ca != cb))
    return d[-1] / max(1, len(a))


# ---------------------------------------------------------------- LLM: 글 -> 명령
def ask_llm(system, user, model=LLM_MODEL):
    """이 PC의 Ollama에 묻기 (수업 client.llm(asr_result, prompt=PROMPT)와 같은 일). 돌려줌: (답, 걸린 초)"""
    from openai import OpenAI
    client = OpenAI(base_url=OLLAMA, api_key="ollama")          # 키는 아무 글자(로컬이라 쓰지 않음)
    t0 = time.perf_counter()
    r = client.chat.completions.create(model=model, temperature=0, seed=42,
                                       messages=[{"role": "system", "content": system}, {"role": "user", "content": user}])
    return r.choices[0].message.content.strip(), time.perf_counter() - t0
