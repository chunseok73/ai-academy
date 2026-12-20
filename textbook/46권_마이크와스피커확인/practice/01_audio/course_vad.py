# 46권 · 10 실습 49 수업 11/25 soo_asr.py의 record_vad를 마이크 대신 WAV 파일에서 0.1초씩 읽게 바꾼 것
# 판단 방법은 수업 코드와 같음: 크기가 threshold보다 크면 말 시작, 그 뒤 조용한 블록이 silence_duration만큼 이어지면 끝
import numpy as np


def record_vad(data, rate, threshold=0.003, silence_duration=1.0, max_duration=15.0):
    """돌려줌: (시작 블록, 끝 블록) 또는 None. 블록 하나 = 0.1초"""
    block = int(rate * 0.1)
    silence_blocks = int(silence_duration / 0.1)
    max_blocks = int(max_duration / 0.1)
    silent_count = 0
    started = None
    for i in range(min(max_blocks, len(data) // block)):
        chunk = data[i * block:(i + 1) * block]                    # 수업: data, _ = stream.read(block)
        level = np.abs(chunk.astype(np.float32) / 32768.0).mean()
        if level > threshold:
            if started is None:
                started = i
            silent_count = 0
        elif started is not None:
            silent_count += 1
            if silent_count >= silence_blocks:
                return started, i + 1
    return (started, min(max_blocks, len(data) // block)) if started is not None else None
