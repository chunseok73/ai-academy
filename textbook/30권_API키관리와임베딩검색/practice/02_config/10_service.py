# 30권 · 7 실습 10 요청 흐름: 10_service.py -> llm.py -> config.py -> .env
from config import settings
from llm import ask

print("모델    :", settings.LLM_MODEL)
print("접속 주소:", settings.LLM_BASE_URL)
print("DB      :", f"{settings.DB_USER}@{settings.DB_HOST}:{settings.DB_PORT}/{settings.DB_NAME}")
print("답      :", ask("파이썬을 한 문장으로 소개해 줘."))
