# 36권 · 8 실습 34 빈칸 완성: 설정을 환경 변수에서 읽기
# 실습을 위해 아래 두 줄로 환경 변수를 정해 둔 상태라고 생각합니다(보통은 터미널이나 .env에서 정함).
import os
from urllib.parse import urlparse

os.environ["OLLAMA_BASE"] = "http://192.168.1.250:11434"     # 수업 10/14의 WSL 서버 주소
os.environ["OLLAMA_TIMEOUT"] = "30"

BASE = "http://localhost:11434"                              # 빈칸 1: 환경 변수 OLLAMA_BASE가 있으면 그 값, 없으면 이 기본값
TIMEOUT = os.environ.get("OLLAMA_TIMEOUT", 180)              # 빈칸 2: 숫자(int)로 바꿔서
u = urlparse(BASE)
print("서버:", u.hostname, "| 포트:", u.port)
print("대기 시간:", TIMEOUT, "| 두 배:", TIMEOUT * 2)
