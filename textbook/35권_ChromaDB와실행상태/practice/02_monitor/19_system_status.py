# 35권 · 8 실습 19 이 PC의 CPU·메모리·디스크·GPU (psutil)
import shutil
import subprocess

import psutil

GB = 2 ** 30
print(f"CPU: 물리 코어 {psutil.cpu_count(logical=False)}개, 논리 코어 {psutil.cpu_count()}개")
print(f"CPU 사용률(1초 동안): {psutil.cpu_percent(interval=1):.0f}%")
m = psutil.virtual_memory()
print(f"메모리: 전체 {m.total / GB:.1f}GB, 사용 {m.used / GB:.1f}GB ({m.percent:.0f}%), 남음 {m.available / GB:.1f}GB")
d = psutil.disk_usage("C:\\")
print(f"C 드라이브: 전체 {d.total / GB:.0f}GB, 남음 {d.free / GB:.0f}GB")

if shutil.which("nvidia-smi"):                    # NVIDIA GPU 드라이버가 있으면 이 명령이 있음
    print(subprocess.run(["nvidia-smi", "--query-gpu=name,memory.total,memory.used",
                          "--format=csv"], capture_output=True, text=True).stdout)
else:
    print("GPU: nvidia-smi가 없습니다 (NVIDIA GPU가 없거나 드라이버가 없음) -> Ollama는 CPU로 실행")
