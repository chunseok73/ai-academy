# 33권 · 7 실습 47 LLM이 고르는 라우터: RAG / GENERAL / WEATHER (수업 10/06 t20, t21)
import re

from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate

from agent_lib import general_answer, llm, rag_answer
from tools import tool_weather

ROUTER_PROMPT = PromptTemplate.from_template("""너는 AI 에이전트의 라우터이다.
아래 질문을 보고, 가장 적절한 행동을 하나 선택하라.
[행동 선택지]
- RAG : 내부 문서(벡터 DB)에 근거해 답해야 하는 경우 (우주, 식민지, 시간선 이야기)
- GENERAL : 일반 지식으로 바로 답할 수 있는 경우
- WEATHER : 특정 도시의 현재 날씨를 묻는 경우
규칙: 반드시 RAG, GENERAL, WEATHER 중 하나만 출력하고 다른 설명은 출력하지 마라.
질문:
{question}""")
CITY_PROMPT = PromptTemplate.from_template(
    "아래 문장에서 날씨를 알고 싶은 도시명을 영어 한 단어로만 출력하세요. (예: Seoul)\n문장: \"{question}\"")
router = ROUTER_PROMPT | llm | StrOutputParser()
city_chain = CITY_PROMPT | llm | StrOutputParser()


def decide_action(question):
    action = router.invoke({"question": question}).strip()
    return action if action in ("RAG", "GENERAL", "WEATHER") else "GENERAL"   # 엉뚱한 답이면 GENERAL


def agent_answer(question):
    action = decide_action(question)
    if action == "RAG":
        return action, rag_answer(question)
    if action == "WEATHER":
        city = re.sub(r"[^a-zA-Z ]", "", city_chain.invoke({"question": question})).strip() or "Seoul"
        return action, f"{city}: {tool_weather(city)}"
    return action, general_answer(question)


if __name__ == "__main__":                 # 직접 실행할 때만 (49_agent_app.py가 불러올 때는 실행 안 함)
    QUESTIONS = ["부산의 오늘 날씨는?", "おおさかのきょうのてんきは どうですか？", "Wie ist das Wetter heute in Berlin?",
                 "K-17 달 식민지에서 발견된 것은?", "다른 시간선에서 경고를 받은 존재는?", "당신의 오늘 기분은?"]
    for q in QUESTIONS:
        print(f"{decide_action(q):<8} <- {q}")
    print()
    for q in [QUESTIONS[0], QUESTIONS[3]]:
        action, answer = agent_answer(q)
        print(f"[Agent 판단] {action} | {q}\n  {answer}\n")
