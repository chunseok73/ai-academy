# 34권 · 8 실습 3 비용과 속도: 로컬은 "시간", 클라우드는 "토큰 요금"
import time

from ollama_lib import LLM, chat, sec

# 클라우드 요금은 회사·모델·시기마다 다릅니다. 아래는 계산 연습용 "가정" 단가입니다(실제 가격 아님).
PRICE_IN = 0.50       # 입력 토큰 100만 개당 달러 (가정)
PRICE_OUT = 1.50      # 출력 토큰 100만 개당 달러 (가정)
WON = 1400            # 1달러 = 1400원 (가정)
PER_DAY = 1000        # 하루 질문 수 (가정)

question = "반도체 테스트 소켓의 접촉 불량 원인 3가지를 각각 한 줄로 알려줘."
chat(LLM, "안녕", num_predict=1)            # 모델을 먼저 메모리에 올려 둠 (불러오는 시간은 8 실습 8에서)
t = time.time()
r = chat(LLM, question)
wall = time.time() - t
tin, tout = r["prompt_eval_count"], r["eval_count"]
print(r["message"]["content"].strip(), "\n")
print(f"토큰: 입력 {tin}개, 출력 {tout}개 | 걸린 시간 {wall:.1f}초 (답 만들기 {sec(r['eval_duration']):.1f}초)")
print(f"로컬 속도: 초당 {tout / sec(r['eval_duration']):.1f}토큰 (이 PC, CPU)")

cloud_one = (tin * PRICE_IN + tout * PRICE_OUT) / 1_000_000 * WON
print(f"\n하루 {PER_DAY}번 묻는다면")
print(f"  클라우드(가정 단가): 하루 약 {cloud_one * PER_DAY:,.0f}원, 기다림은 회사 서버 속도")
print(f"  로컬(이 PC 한 대): 요금 0원, 하나씩 처리하면 약 {wall * PER_DAY / 3600:.1f}시간")
