# 30권 · 7 실습 10 LLM 호출을 맡는 모듈 (설정은 config에서만 가져옴)
from openai import OpenAI

from config import settings


def make_client():
    if not settings.OPENAI_API_KEY:
        raise SystemExit(".env에 OPENAI_API_KEY가 없습니다. .env.example을 복사해 .env를 만드세요.")
    return OpenAI(api_key=settings.OPENAI_API_KEY, base_url=settings.LLM_BASE_URL or None)


def ask(question, system="항상 한국어로만 답합니다."):
    client = make_client()
    r = client.chat.completions.create(
        model=settings.LLM_MODEL, temperature=0, seed=42,
        messages=[{"role": "system", "content": system}, {"role": "user", "content": question}],
    )
    return r.choices[0].message.content.strip()
