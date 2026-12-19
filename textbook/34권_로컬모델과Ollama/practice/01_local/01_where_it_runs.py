# 34권 · 8 실습 1 로컬 모델은 어디에서 돌아가나: 서버, 모델 파일, 이 PC의 메모리
import ctypes
import os

from ollama_lib import BASE, call, gb


class MemoryStatus(ctypes.Structure):          # Windows에 메모리 크기를 묻는 구조체
    _fields_ = [("dwLength", ctypes.c_ulong), ("dwMemoryLoad", ctypes.c_ulong),
                ("ullTotalPhys", ctypes.c_ulonglong), ("ullAvailPhys", ctypes.c_ulonglong),
                ("ullTotalPageFile", ctypes.c_ulonglong), ("ullAvailPageFile", ctypes.c_ulonglong),
                ("ullTotalVirtual", ctypes.c_ulonglong), ("ullAvailVirtual", ctypes.c_ulonglong),
                ("ullAvailExtendedVirtual", ctypes.c_ulonglong)]


ms = MemoryStatus()
ms.dwLength = ctypes.sizeof(ms)
ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(ms))
ram = ms.ullTotalPhys / 2**30                  # 메모리는 1GB = 2의 30제곱 바이트로 셈

# (1) 서버: 이 PC 안의 Ollama 프로그램
print("(1) 모델 서버:", BASE, "| Ollama", call("GET", "/api/version")["version"])

# (2) 모델 파일: 이 PC에 받아 둔 모델 (ollama list와 같은 정보)
print("\n(2) 받아 둔 모델")
for m in sorted(call("GET", "/api/tags")["models"], key=lambda m: m["size"]):
    d = m["details"]
    print(f"  {m['name']:28} {gb(m['size']):4.1f}GB | 파라미터 {d['parameter_size']:>7} | 양자화 {d['quantization_level']}")

# (3) 실행할 곳: 이 PC의 CPU와 메모리
print(f"\n(3) 이 PC: CPU 논리 코어 {os.cpu_count()}개, 메모리 {ram:.0f}GB")

# (4) 파일 크기 어림: 파라미터 수 x 한 개에 쓰는 비트 / 8 = 바이트
for name, params, bits in [("qwen2.5 7B, 4비트", 7.6e9, 4.85), ("qwen2.5 7B, 16비트", 7.6e9, 16),
                           ("llama3.1 8B, 4비트", 8.0e9, 4.85), ("70B, 4비트", 70e9, 4.85)]:
    size = gb(params * bits / 8)
    print(f"  {name:20} 약 {size:5.1f}GB -> {'이 PC 메모리에 들어감' if size < ram * 0.6 else '이 PC에는 너무 큼'}")
