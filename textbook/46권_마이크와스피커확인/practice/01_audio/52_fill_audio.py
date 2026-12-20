# 46권 · 10 실습 52 빈칸 채우기: 소리 계산 함수
# 밑줄 빈칸 다섯 곳을 채웁니다. 확인: py 52_fill_check.py
import math


def bytes_per_second(rate, bits, channels):
    """1초 녹음의 바이트 수 (S16_LE는 bits 16)"""
    return rate * (bits // ____) * channels                                 # (1)


def wav_size(seconds, rate, bits, channels):
    """WAV 파일 크기 = 머리 44바이트 + 소리"""
    return ____ + round(seconds * bytes_per_second(rate, bits, channels))  # (2)


def level(samples):
    """정수 값들의 크기: |값| / 32768 의 평균 (수업 soo_asr.py)"""
    return sum(____(v) for v in samples) / len(samples) / 32768             # (3)


def to_db(x):
    """크기를 데시벨로: 20 × log10(x). 0이면 -무한대"""
    return 20 * math.____(x) if x > 0 else -math.inf                        # (4)


def device_name(card, device, plug=True):
    """수업 11/24 'plughw:2,0' 같은 장치 이름"""
    return ("plughw" if plug else "hw") + f":{card}____{device}"            # (5) 사이 글자
