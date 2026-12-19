# 34권 · 8 실습 2 같은 코드, 두 곳: 로컬(Ollama)과 클라우드(OpenAI)
# 바뀌는 것은 base_url, api_key, model 세 값뿐입니다.
# 클라우드는 키와 비용이 필요하므로 기본으로는 보내지 않고 "무엇을 어디로 보낼지"만 보여 줍니다.
import os
import sys

from openai import OpenAI

PLACES = {
    "로컬": {"base_url": "http://localhost:11434/v1", "api_key": "ollama",       # Ollama는 키를 검사하지 않음
             "model": "qwen2.5:7b-instruct-q4_K_M"},
    "클라우드": {"base_url": "https://api.openai.com/v1", "api_key": os.environ.get("OPENAI_API_KEY"),
              "model": "gpt-4o-mini"},
}
question = "반도체 테스트 소켓이 무엇인지 한 문장으로 설명해줘."
send_cloud = "--cloud" in sys.argv          # 클라우드로 보내려면 직접 --cloud를 붙여 실행

for place, cfg in PLACES.items():
    key = cfg["api_key"]
    print(f"[{place}] base_url={cfg['base_url']}  model={cfg['model']}  "
          f"키={'없음' if not key else ('ollama(형식만)' if key == 'ollama' else key[:3] + '...(가림)')}")
    if place == "클라우드" and not (send_cloud and key):
        print("  보내지 않음: 키를 .env나 환경 변수에 넣고 --cloud를 붙여야 보냅니다 (질문 글이 회사 밖 서버로 나감)\n")
        continue
    client = OpenAI(base_url=cfg["base_url"], api_key=key)
    r = client.chat.completions.create(model=cfg["model"], temperature=0, seed=42, max_tokens=120,
                                       messages=[{"role": "user", "content": question}])
    print("  답:", r.choices[0].message.content.strip())
    print("  토큰:", r.usage.prompt_tokens, "+", r.usage.completion_tokens, "\n")
