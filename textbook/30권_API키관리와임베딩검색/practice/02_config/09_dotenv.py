# 30권 · 7 실습 9 .env 파일에서 설정 읽기(python-dotenv)
import os
from pathlib import Path

from dotenv import load_dotenv

ENV_PATH = Path(__file__).parent / ".env"

print("(1) 읽기 전 LLM_MODEL:", os.getenv("LLM_MODEL"))
print("(2) load_dotenv:", load_dotenv(ENV_PATH))           # 파일을 찾아 읽었으면 True
print("(3) 읽은 뒤 LLM_MODEL:", os.getenv("LLM_MODEL"))

port = os.getenv("DB_PORT")
print("(4) DB_PORT:", repr(port), type(port).__name__, "-> int:", int(port))   # 환경 변수는 항상 글자
print("(5) 없는 이름:", os.getenv("NO_SUCH_NAME"), "/ 기본값을 주면:", os.getenv("NO_SUCH_NAME", "기본값"))

key = os.getenv("OPENAI_API_KEY")
print("(6) 키는 화면에 그대로 찍지 않기:", key[:2] + "*" * (len(key) - 2))

try:
    int(os.getenv("NO_SUCH_PORT"))                          # 이름을 잘못 쓰면 None이 int로 감
except TypeError as e:
    print("(7) 없는 값을 int로:", type(e).__name__)

os.environ["LLM_MODEL"] = "llama3.2"                        # 이미 있는 환경 변수는
load_dotenv(ENV_PATH)
print("(8) 덮어쓰지 않음:", os.getenv("LLM_MODEL"))
load_dotenv(ENV_PATH, override=True)
print("(8) override=True:", os.getenv("LLM_MODEL"))
