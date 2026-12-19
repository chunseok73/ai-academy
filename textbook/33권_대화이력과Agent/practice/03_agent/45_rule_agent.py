# 33권 · 7 실습 45 낱말 규칙으로 고르는 Agent (수업 10/06 t18_agent)
from agent_lib import general_answer, rag_answer

KEYWORDS = ["설명", "무엇", "누구", "알려줘", "정의", "어떤", "차이"]


def decide_action(question):
    """아주 단순한 규칙 기반 Agent: 낱말이 있으면 RAG"""
    return "RAG" if any(k in question for k in KEYWORDS) else "GENERAL"


QUESTIONS = ["K-17 달 식민지에서 발견된 것은 무엇이야?", "K-17 달 식민지에서 발견된 것은?",
             "다른 시간선에서 경고를 받은 존재는 누구야?", "당신의 오늘 기분은?"]
for q in QUESTIONS:
    print(f"{decide_action(q):<8} <- {q}")

print()
for q in QUESTIONS[:2]:                                  # 같은 뜻, 낱말 하나 차이
    action = decide_action(q)
    answer = rag_answer(q) if action == "RAG" else general_answer(q)
    print(f"[Agent 판단] {action} | {q}\n  {answer}\n")
