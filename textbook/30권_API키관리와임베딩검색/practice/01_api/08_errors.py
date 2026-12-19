# 30권 · 7 실습 8 호출이 실패하는 경우와 오류 처리
import os

import openai
from openai import OpenAI

MODEL = "qwen2.5:7b-instruct-q4_K_M"
os.environ.pop("OPENAI_API_KEY", None)        # 이 실행에서만 키 환경 변수를 비움

# (1) 키 없이 클라이언트를 만들면
try:
    OpenAI()
except openai.OpenAIError as e:
    print("(1) 키 없음     :", type(e).__name__, "-", str(e)[:40])

# (2) 서버가 꺼져 있으면 (아무도 듣지 않는 포트)
off = OpenAI(base_url="http://localhost:11999/v1", api_key="ollama", max_retries=0, timeout=5)
try:
    off.chat.completions.create(model=MODEL, messages=[{"role": "user", "content": "hi"}])
except openai.APIConnectionError as e:
    print("(2) 서버 없음   :", type(e).__name__)

# (3) 없는 모델 이름
client = OpenAI(base_url="http://localhost:11434/v1", api_key="ollama", max_retries=0)
try:
    client.chat.completions.create(model="no-such-model", messages=[{"role": "user", "content": "hi"}])
except openai.NotFoundError as e:
    print("(3) 모델 없음   :", type(e).__name__, "상태 코드", e.status_code)

# (4) 오류 종류마다 다르게 안내하기
def safe_ask(client, question):
    try:
        r = client.chat.completions.create(model=MODEL, max_tokens=20, temperature=0, seed=42,
                                           messages=[{"role": "user", "content": question}])
        return r.choices[0].message.content
    except openai.APIConnectionError:
        return "[서버에 연결할 수 없습니다. Ollama가 켜져 있는지 확인하세요]"
    except openai.APIStatusError as e:
        return f"[서버가 오류로 답했습니다: {e.status_code}]"


print("(4) 서버 없음   :", safe_ask(off, "안녕"))
print("(4) 정상       :", safe_ask(client, "1+1은? 숫자만 답해."))
